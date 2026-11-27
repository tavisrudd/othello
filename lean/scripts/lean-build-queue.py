#!/usr/bin/env python3
"""Run an explicit queue of Lean targets unattended.

The caller launches one sequence, walks away, and later reads an atomic status file instead of
spending agent turns polling Lake.  A single build-owner lock is acquired before the quiet-state
check and held for the whole run, so two runners cannot both observe a quiet tree and launch.

`build` is the front door and requires no decision beforehand: it queues behind any current owner
rather than refusing, waits in the foreground, prints the outcome and the first errors itself, and
hands back a single `await` command when a build outlasts the caller's window.  `await` blocks on
one run for a caller that cannot poll, and `lock` names the current owner for reporting.  Neither
`await` nor `lock` mutates anything, and neither is a reservation: the only protection against two
concurrent builds is the atomic lock acquisition inside `run`.

This is an orchestration tool.  It builds the targets it is given, waits for or refuses a busy
tree, and terminates only the child it started itself.  It never kills, cleans, or rebuilds work
owned by another lane.
"""

from __future__ import annotations

import argparse
import errno
import fcntl
import json
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, NoReturn

LEAN_ROOT_DEFAULT = Path(__file__).resolve().parents[1]
MODULE_RE = re.compile(r"[A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)*\Z")
STATE_ROOT_DEFAULT = Path.home() / ".cache" / "othello-lean-build"
PROFILE_FILE_DEFAULT = Path(__file__).resolve().with_name("lean-build-profiles.json")
MOUNTINFO_DEFAULT = Path("/proc/self/mountinfo")
# A detached child starts in the Lean root, not in its caller's directory.  The launcher records
# the caller's directory here so the child resolves relative path options exactly as the caller
# meant them; the child removes it from its own environment before spawning anything.
CALLER_CWD_ENV = "LEAN_BUILD_QUEUE_CALLER_CWD"

EXIT_OK = 0
EXIT_BUILD_FAILED = 1
EXIT_REFUSED = 2
EXIT_TIMED_OUT = 124
EXIT_INVALID = 125
EXIT_ABANDONED = 126
EXIT_INTERRUPTED = 130

# Lake's `bin/lake` execs `lake.orig`, so `pgrep -x lake` never matches a live build.
BUSY_COMMANDS = ("lake.orig", "lean")

_child: subprocess.Popen[bytes] | None = None
_interrupted = False


class Refused(Exception):
    def __init__(self, message: str, code: int = EXIT_REFUSED) -> None:
        super().__init__(message)
        self.code = code


def fail(message: str, code: int = EXIT_REFUSED) -> NoReturn:
    raise Refused(message, code)


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def atomic_write_json(path: Path, data: dict[str, Any]) -> None:
    """Replace `path` with `data`, so a reader never sees a torn or half-written state."""
    temporary = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    with temporary.open("w") as stream:
        json.dump(data, stream, indent=2, sort_keys=True)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temporary, path)


def read_json(path: Path) -> dict[str, Any] | None:
    try:
        data = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError):
        return None
    return data if isinstance(data, dict) else None


def read_meminfo(path: Path) -> dict[str, int]:
    """Read selected /proc/meminfo values as MiB."""
    values: dict[str, int] = {}
    try:
        lines = path.read_text().splitlines()
    except OSError as error:
        fail(f"cannot read memory information from {path}: {error}")
    for line in lines:
        fields = line.split()
        if len(fields) >= 2 and fields[0] in {"MemTotal:", "MemAvailable:"}:
            values[fields[0][:-1]] = int(fields[1]) // 1024
    if set(values) != {"MemTotal", "MemAvailable"}:
        fail(f"{path} does not contain MemTotal and MemAvailable")
    return values


def _unescape_mount(value: str) -> str:
    return value.replace("\\040", " ").replace("\\011", "\t").replace("\\134", "\\")


def filesystem_type(path: Path, mountinfo: Path) -> tuple[str, Path]:
    """Return the longest matching mount point and its filesystem type."""
    resolved = path.expanduser().resolve()
    existing = resolved
    while not existing.exists() and existing != existing.parent:
        existing = existing.parent
    matches: list[tuple[int, str, Path]] = []
    try:
        lines = mountinfo.read_text().splitlines()
    except OSError as error:
        fail(f"cannot read mount information from {mountinfo}: {error}")
    for line in lines:
        try:
            left, right = line.split(" - ", 1)
            left_fields = left.split()
            mount_point = Path(_unescape_mount(left_fields[4])).resolve()
            fs_type = right.split()[0]
        except (IndexError, ValueError):
            continue
        if existing == mount_point or existing.is_relative_to(mount_point):
            matches.append((len(str(mount_point)), fs_type, mount_point))
    if not matches:
        fail(f"cannot identify the filesystem containing {resolved}")
    _, fs_type, mount_point = max(matches)
    return fs_type, mount_point


def insecure_ancestor(path: Path) -> str | None:
    """Name the first existing ancestor of `path` that another account could rewrite.

    The deepest existing directory must belong to the current account; every directory above it
    must belong to the current account or root.  No directory on the chain may be group- or
    world-writable, sticky or not, since either would let another account replace an entry.
    """
    uid = os.getuid()
    existing = path
    while not existing.exists() and existing != existing.parent:
        existing = existing.parent
    deepest = True
    for directory in (existing, *existing.parents):
        try:
            info = directory.lstat()
        except OSError as error:
            return f"{directory} cannot be inspected: {error}"
        owners = {uid} if deepest else {uid, 0}
        if info.st_uid not in owners:
            return f"{directory} is owned by uid {info.st_uid}"
        if info.st_mode & 0o022:
            return f"{directory} is writable by other accounts (mode {info.st_mode & 0o7777:o})"
        deepest = False
    return None


def home_state_path(path: Path, what: str, home: Path | None = None) -> Path:
    """Resolve state that must live under $HOME, admitting a home-rooted symlink that leaves it.

    The policy is that run state is named under $HOME.  A path that resolves under $HOME is
    accepted as before.  A path that is named under $HOME but resolves outside it -- the usual
    case is ~/.cache/othello-lean-build symlinked onto a separate disk -- is resolved once, and
    the resolved target is accepted only when every directory on its chain is controlled by this
    account (see `insecure_ancestor`).  A path not named under $HOME is still refused.  The
    returned path is the resolved one, so no later step follows the symlink again.  The separate
    memory-backed filesystem check applies to the resolved path in every case.
    """
    homes = {Path.home().resolve(), Path(os.path.abspath(Path.home()))} if home is None else {home}
    lexical = Path(os.path.abspath(path.expanduser()))
    resolved = lexical.resolve()
    if any(resolved.is_relative_to(base) for base in homes):
        return resolved
    shown = min(homes, key=lambda base: len(str(base)))
    if not any(lexical.is_relative_to(base) for base in homes):
        fail(f"{what} must be disk-backed under {shown}, not {resolved}")
    problem = insecure_ancestor(resolved)
    if problem is not None:
        fail(
            f"{what} must be disk-backed under {shown}; {lexical} resolves to {resolved}, "
            f"and {problem}"
        )
    return resolved


def absolutize_path_arguments(args: argparse.Namespace) -> None:
    """Resolve every relative path option against the caller's directory, once, at parse time.

    A detached launch re-executes this script from the Lean root, so a relative path left in its
    argv would otherwise be resolved against the Lean root (a relative --lean-root against
    itself).  The launcher passes its own directory through CALLER_CWD_ENV for exactly this.
    """
    base = os.environ.pop(CALLER_CWD_ENV, None)
    for name, value in vars(args).items():
        if not isinstance(value, Path):
            continue
        expanded = value.expanduser()
        if expanded.is_absolute():
            setattr(args, name, expanded)
            continue
        if base is None:
            try:
                base = os.getcwd()
            except OSError as error:
                fail(f"cannot resolve relative path {value}: no current directory ({error})")
        setattr(args, name, Path(os.path.abspath(Path(base) / expanded)))


def load_profiles(path: Path) -> dict[str, dict[str, Any]]:
    data = read_json(path)
    if data is None or not isinstance(data.get("profiles"), dict):
        fail(f"no readable resource profiles in {path}")
    profiles = data["profiles"]
    if not all(isinstance(name, str) and isinstance(profile, dict) for name, profile in profiles.items()):
        fail(f"malformed resource profiles in {path}")
    return profiles


def resource_plan(args: argparse.Namespace) -> dict[str, Any]:
    profiles = load_profiles(args.profile_file.expanduser().resolve())
    if args.profile not in profiles:
        fail(f"unknown resource profile {args.profile!r}; choose one of {', '.join(sorted(profiles))}")
    profile = profiles[args.profile]
    required = {"verified_max_threads", "reserve_mib"}
    if not required.issubset(profile):
        fail(f"resource profile {args.profile!r} is missing {sorted(required - set(profile))}")

    verified_max = int(profile["verified_max_threads"])
    reserve_mib = int(profile["reserve_mib"])
    if args.threads > verified_max:
        fail(
            f"profile {args.profile!r} permits at most {verified_max} threads; "
            f"requested {args.threads}"
        )

    memory = read_meminfo(args.meminfo)
    tmp_fs_type, tmp_mount = filesystem_type(args.tmp_path, args.mountinfo)
    measured_tmp_used = shutil.disk_usage(args.tmp_path).used // (1024 * 1024)
    tmp_used_mib = args.tmp_used_mib if args.tmp_used_mib is not None else measured_tmp_used
    tmp_ram_mib = tmp_used_mib if tmp_fs_type in {"tmpfs", "ramfs"} else 0
    worker_peak = profile.get("worker_peak_mib")
    workload_peak_mib = 0
    if worker_peak is not None:
        worker_peak = int(worker_peak)
        workload_peak_mib = args.threads * worker_peak
        checker_peak = int(profile.get("shared_checker_peak_mib", 0))
        sibling_peak = int(profile.get("concurrent_sibling_peak_mib", worker_peak))
        if checker_peak:
            workload_peak_mib = max(
                workload_peak_mib,
                checker_peak + max(0, args.threads - 1) * sibling_peak,
            )

    required_total_mib = reserve_mib + tmp_ram_mib + workload_peak_mib
    if required_total_mib >= memory["MemTotal"]:
        fail(
            f"resource profile {args.profile!r} is unsafe: requires {required_total_mib} MiB "
            f"including reserve/tmpfs, host has {memory['MemTotal']} MiB"
        )
    if workload_peak_mib and memory["MemAvailable"] < workload_peak_mib + 1024:
        fail(
            f"insufficient memory currently available for {args.profile!r}: "
            f"need at least {workload_peak_mib + 1024} MiB, have {memory['MemAvailable']} MiB"
        )
    return {
        "profile": args.profile,
        "description": profile.get("description", ""),
        "threads": args.threads,
        "verified_max_threads": verified_max,
        "reserve_mib": reserve_mib,
        "worker_peak_mib": worker_peak,
        "workload_peak_mib": workload_peak_mib,
        "tmp_used_mib": tmp_used_mib,
        "tmp_ram_mib": tmp_ram_mib,
        "tmp_filesystem": tmp_fs_type,
        "tmp_mount": str(tmp_mount),
        "required_total_mib": required_total_mib,
        "mem_total_mib": memory["MemTotal"],
        "mem_available_mib": memory["MemAvailable"],
    }


def lock_slug(lean_root: Path) -> str:
    return str(lean_root).strip("/").replace("/", "_") or "root"


def acquire_lock(
    path: Path,
    run_id: str,
    targets: list[str],
    wait_seconds: int = 0,
    poll_seconds: int = 60,
):
    """Take the build-owner lock, waiting when requested, or name the current owner.

    The lock is an open file description held for the process lifetime: the kernel releases it on
    exit, including an OOM kill, so a crashed run never wedges the queue.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    stream = path.open("a+")
    deadline = time.monotonic() + wait_seconds
    while True:
        try:
            fcntl.flock(stream.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            break
        except OSError as error:
            if error.errno not in (errno.EACCES, errno.EAGAIN):
                stream.close()
                raise
            stream.seek(0)
            owner = stream.read().strip()
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                stream.close()
                fail(f"another build owner holds {path}: {owner or 'unidentified owner'}")
            print(
                f"waiting for build owner to release {path}: "
                f"{owner or 'unidentified owner'}",
                flush=True,
            )
            try:
                _sleep(min(poll_seconds, max(1, int(remaining))))
            except Interrupted:
                stream.close()
                raise
    stream.seek(0)
    stream.truncate()
    json.dump({"run_id": run_id, "pid": os.getpid(), "since": utc_now(), "targets": targets}, stream)
    stream.write("\n")
    stream.flush()
    os.fsync(stream.fileno())
    return stream


def busy_commands(pgrep: str) -> list[str]:
    live = []
    for name in BUSY_COMMANDS:
        result = subprocess.run(
            [pgrep, "-x", name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False
        )
        if result.returncode == 0:
            live.append(name)
        elif result.returncode != 1:
            fail(f"pgrep -x {name} failed with exit code {result.returncode}")
    return live


def wait_for_quiet(pgrep: str, wait_seconds: int, poll_seconds: int) -> None:
    """Block until no foreign Lean/Lake process is live, or refuse.

    Only reached while holding the build-owner lock, and only between our own targets, so anything
    seen here belongs to someone else.  We wait it out; we never touch it.

    An agent sandbox may have a private PID namespace that hides host builds, so a quiet result is
    a second line of defense behind the lock, not proof that the tree is idle.
    """
    waited = 0
    while True:
        if _interrupted:
            raise Interrupted
        live = busy_commands(pgrep)
        if not live:
            return
        if waited >= wait_seconds:
            fail(
                f"a foreign Lean build is live ({', '.join(live)}); "
                f"waited {waited}s. Re-run with --wait-quiet-seconds to queue behind it."
            )
        print(f"waiting for a foreign Lean build to finish ({', '.join(live)})", flush=True)
        _sleep(min(poll_seconds, wait_seconds - waited))
        waited += poll_seconds


def _sleep(seconds: int) -> None:
    """Sleep in short slices so a SIGTERM during a long quiet-wait is noticed promptly."""
    for _ in range(max(seconds, 0)):
        if _interrupted:
            raise Interrupted
        time.sleep(1)


class Interrupted(Exception):
    pass


def _handle_signal(signum: int, _frame: object) -> None:
    global _interrupted
    _interrupted = True
    if _child is not None and _child.poll() is None:
        try:
            os.killpg(os.getpgid(_child.pid), signal.SIGTERM)
        except (ProcessLookupError, PermissionError):
            pass


def spawn_and_wait(
    argv: list[str],
    log_path: Path,
    env: dict[str, str],
    cwd: Path,
    heartbeat: Callable[[int], None] | None = None,
    heartbeat_seconds: int = 10,
) -> int:
    """Run one child in its own session, capturing everything to `log_path`."""
    global _child
    if _interrupted:
        raise Interrupted
    with log_path.open("wb") as log:
        log.write(f"$ {' '.join(argv)}\n".encode())
        log.flush()
        try:
            _child = subprocess.Popen(
                argv, cwd=cwd, env=env, stdout=log, stderr=subprocess.STDOUT, start_new_session=True
            )
        except OSError as error:
            fail(f"cannot start {argv[0]}: {error}")
        try:
            while True:
                try:
                    code = _child.wait(timeout=heartbeat_seconds)
                    break
                except subprocess.TimeoutExpired:
                    if heartbeat is not None:
                        heartbeat(_child.pid)
        finally:
            _child = None
    if _interrupted:
        raise Interrupted
    return code


def shell_script(threads: int, lake_args: str) -> str:
    # LEAN_NUM_THREADS sizes Lake's Lean task pool, but it is not a strict external-process cap:
    # the main task and a worker can still launch sibling module builds together. High-memory
    # sibling modules must therefore be named as separate queue targets so this runner invokes them
    # in separate Lake processes.
    return f"export LEAN_NUM_THREADS={threads}; exec lake build {lake_args}"


def nix_argv(nix: str, threads: int, lake_args: str) -> list[str]:
    return [nix, "develop", "--command", "bash", "-lc", shell_script(threads, lake_args)]


def build_inner_argv(args: argparse.Namespace, target: str, threads: int) -> list[str]:
    argv: list[str] = []
    if args.cores:
        argv += [args.taskset_binary, "-c", args.cores]
    # choom selects this build as the OOM victim so the kernel sacrifices a worker of ours instead
    # of an unrelated process.  Containment, not permission to oversubscribe memory.
    argv += [args.choom_binary, "-n", str(args.choom_adjust), "--"]
    argv += [args.time_binary, "-v"]
    argv += nix_argv(args.nix_binary, threads, quote(target))
    return argv


def build_argv(args: argparse.Namespace, target: str, threads: int) -> list[str]:
    """Every real Lake build is captured by the shared bounded-output wrapper."""
    return [args.run_quiet_binary, shlex.join(build_inner_argv(args, target, threads))]


def cache_get_inner_argv(args: argparse.Namespace) -> list[str]:
    """Guard Mathlib cache restoration with the same controls as a real build."""
    argv: list[str] = []
    if args.cores:
        argv += [args.taskset_binary, "-c", args.cores]
    argv += [args.choom_binary, "-n", str(args.choom_adjust), "--"]
    argv += [args.time_binary, "-v"]
    argv += [
        args.nix_binary,
        "develop",
        "--command",
        "bash",
        "-lc",
        "export LEAN_NUM_THREADS=1; exec lake exe cache get",
    ]
    return argv


def cache_get_argv(args: argparse.Namespace) -> list[str]:
    """Capture cache restoration through the shared bounded-output wrapper."""
    return [args.run_quiet_binary, shlex.join(cache_get_inner_argv(args))]


def probe_argv(args: argparse.Namespace, targets: list[str]) -> list[str]:
    joined = " ".join(quote(target) for target in targets)
    return nix_argv(args.nix_binary, 1, f"--no-build {joined}")


def quote(value: str) -> str:
    return f"'{value}'"


def telemetry(log_path: Path) -> dict[str, str]:
    """Pull GNU `time -v` wall clock and peak RSS out of a target log."""
    wanted = {
        "Elapsed (wall clock) time": "wall_clock",
        "Maximum resident set size": "max_rss_kbytes",
        "Exit status": "exit_status",
    }
    found: dict[str, str] = {}
    try:
        lines = log_path.read_text(errors="replace").splitlines()
    except OSError:
        return found
    for line in lines:
        for prefix, key in wanted.items():
            # Split on ": ", not ":" -- GNU time labels embed colons, as in
            # "Elapsed (wall clock) time (h:mm:ss or m:ss): 0:01.23".
            if prefix in line and ": " in line:
                found[key] = line.split(": ", 1)[1].strip()
    return found


def tail(log_path: Path, lines: int) -> str:
    if lines == 0:
        return ""
    try:
        content = log_path.read_text(errors="replace").splitlines()
    except OSError as error:
        return f"(cannot read {log_path}: {error})"
    return "\n".join(content[-lines:])


def quiet_evidence(root: Path) -> tuple[Path, Path, Path]:
    runs = sorted(path for path in root.iterdir() if path.is_dir()) if root.is_dir() else []
    if len(runs) != 1:
        fail(f"run-quiet produced {len(runs)} result directories under {root}, expected one")
    run = runs[0]
    return run, run / "stdout.log", run / "stderr.log"


def diagnostic_tail(stdout_log: Path, stderr_log: Path, lines: int) -> str:
    chunks = [tail(stderr_log, lines), tail(stdout_log, lines)]
    combined = "\n".join(chunk for chunk in chunks if chunk)
    return "\n".join(combined.splitlines()[-lines:]) if lines else ""


def toolchain_state(lean_root: Path) -> dict[str, Any]:
    """Record what the run was built from, so a later reader can attribute its artifacts."""
    state: dict[str, Any] = {}
    toolchain = lean_root / "lean-toolchain"
    if toolchain.is_file():
        state["lean_toolchain"] = toolchain.read_text().strip()
    git = shutil.which("git")
    if git is not None:
        head = subprocess.run(
            [git, "rev-parse", "HEAD"], cwd=lean_root, capture_output=True, text=True, check=False
        )
        if head.returncode == 0:
            state["git_head"] = head.stdout.strip()
        dirty = subprocess.run(
            [git, "status", "--porcelain"], cwd=lean_root, capture_output=True, text=True, check=False
        )
        if dirty.returncode == 0:
            state["git_dirty"] = bool(dirty.stdout.strip())
    return state


class Status:
    """The single terminal-status file, rewritten atomically at every transition."""

    def __init__(self, path: Path, run_id: str, targets: list[str]) -> None:
        self.path = path
        self.data: dict[str, Any] = {
            "format": 1,
            "run_id": run_id,
            "state": "running",
            "pid": os.getpid(),
            "started_utc": utc_now(),
            "heartbeat_utc": utc_now(),
            "targets": targets,
            "results": [],
            "current_target": None,
            "phase": None,
            "active_child_pid": None,
            "finished_utc": None,
            "exit_code": None,
            "failed_target": None,
        }
        self.flush()

    def flush(self) -> None:
        self.data["heartbeat_utc"] = utc_now()
        atomic_write_json(self.path, self.data)

    def start_target(self, target: str, phase: str) -> None:
        self.data["current_target"] = target
        self.data["phase"] = phase
        self.data["active_child_pid"] = None
        self.flush()

    def heartbeat(self, child_pid: int) -> None:
        self.data["active_child_pid"] = child_pid
        self.flush()

    def record(self, target: str, outcome: str, **extra: Any) -> None:
        entry = {"target": target, "outcome": outcome}
        entry.update(extra)
        self.data["results"].append(entry)
        self.data["current_target"] = None
        self.data["phase"] = None
        self.data["active_child_pid"] = None
        self.flush()

    def finish(self, state: str, exit_code: int, failed_target: str | None = None) -> None:
        self.data["state"] = state
        self.data["exit_code"] = exit_code
        self.data["failed_target"] = failed_target
        self.data["current_target"] = None
        self.data["phase"] = None
        self.data["active_child_pid"] = None
        self.data["finished_utc"] = utc_now()
        self.flush()


def command_run(args: argparse.Namespace) -> int:
    lean_root = args.lean_root.expanduser().resolve()
    if not (lean_root / "lakefile.lean").is_file() and not (lean_root / "lakefile.toml").is_file():
        fail(f"{lean_root} is not a Lake package")

    serial_targets = list(dict.fromkeys(args.serial_first))
    targets = list(dict.fromkeys([*serial_targets, *args.targets]))
    for target in targets:
        if not MODULE_RE.fullmatch(target):
            fail(f"invalid module name: {target!r}")
    aggregate = args.aggregate or targets
    for target in aggregate:
        if not MODULE_RE.fullmatch(target):
            fail(f"invalid aggregate module name: {target!r}")

    plan = resource_plan(args)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    run_id = f"{stamp}-{uuid.uuid4().hex[:8]}"
    run_dir = home_state_path(args.run_dir or STATE_ROOT_DEFAULT / f"run-{run_id}", "run state")
    run_fs_type, run_mount = filesystem_type(run_dir, args.mountinfo)
    if run_fs_type in {"tmpfs", "ramfs"}:
        fail(f"run state must be disk-backed; {run_dir} is on {run_fs_type} at {run_mount}")
    logs = run_dir / "logs"
    logs.mkdir(parents=True, exist_ok=True)

    lock_file = args.lock_file or STATE_ROOT_DEFAULT / "locks" / f"{lock_slug(lean_root)}.lock"
    lock_file = lock_file.expanduser().resolve()

    pgrep = shutil.which(args.pgrep_binary)
    if pgrep is None:
        fail(f"{args.pgrep_binary} is unavailable; cannot check for a live foreign build")

    signal.signal(signal.SIGINT, _handle_signal)
    signal.signal(signal.SIGTERM, _handle_signal)

    # Lock first, quiet check second: the reverse order is the race this runner exists to close.
    lock = acquire_lock(
        lock_file,
        run_id,
        targets,
        wait_seconds=(
            args.wait_quiet_seconds
            if args.wait_lock_seconds is None
            else args.wait_lock_seconds
        ),
        poll_seconds=args.poll_seconds,
    )

    env = os.environ.copy()
    # Popen(cwd=...) changes the process directory but does not rewrite an explicitly inherited
    # PWD.  Wrappers such as run-quiet may treat PWD as authoritative and otherwise start
    # `nix develop` from the caller's directory (for example rust/) instead of this Lake package.
    env["PWD"] = str(lean_root)
    env["LEAN_NUM_THREADS"] = str(args.threads)

    manifest = {
        "format": 1,
        "run_id": run_id,
        "created_utc": utc_now(),
        "lean_root": str(lean_root),
        "run_dir": str(run_dir),
        "lock_file": str(lock_file),
        "targets": targets,
        "aggregate": aggregate,
        "resources": {
            "cores": args.cores,
            "lean_num_threads": args.threads,
            "choom_adjust": args.choom_adjust,
            "cache_mode": args.cache_mode,
            "plan": plan,
        },
        "serial_first": serial_targets,
        "logs": {target: str(logs / f"{target}.log") for target in targets},
        "source": toolchain_state(lean_root),
    }
    atomic_write_json(run_dir / "manifest.json", manifest)
    status = Status(run_dir / "status.json", run_id, targets)
    print(f"run dir: {run_dir}")
    print(f"status:  {sys.argv[0]} status {run_dir}")

    cache_attempted = False
    try:
        for target in targets:
            wait_for_quiet(pgrep, args.wait_quiet_seconds, args.poll_seconds)
            status.start_target(target, "trace-probe")
            probe_log = logs / f"{target}.nobuild.log"
            if spawn_and_wait(
                probe_argv(args, [target]),
                probe_log,
                env,
                lean_root,
                status.heartbeat,
                args.heartbeat_seconds,
            ) == 0:
                print(f"already current, skipping {target}", flush=True)
                status.record(target, "skipped-current", log=str(probe_log))
                continue

            if args.cache_mode != "off" and not cache_attempted:
                cache_attempted = True
                status.start_target("<mathlib cache get>", "cache-restore")
                cache_log = logs / "mathlib-cache-get.log"
                cache_quiet_root = logs / "mathlib-cache-get.quiet" / run_id
                cache_env = env.copy()
                cache_env["RUN_QUIET_LOGDIR"] = str(cache_quiet_root)
                print("starting guarded Mathlib cache restoration", flush=True)
                cache_code = spawn_and_wait(
                    cache_get_argv(args),
                    cache_log,
                    cache_env,
                    lean_root,
                    status.heartbeat,
                    args.heartbeat_seconds,
                )
                cache_quiet_dir, cache_stdout, cache_stderr = quiet_evidence(cache_quiet_root)
                cache_measured = telemetry(cache_stderr)
                if cache_code == 0:
                    print(f"Mathlib cache restored {cache_measured}", flush=True)
                    status.record(
                        "<mathlib cache get>",
                        "cache-restored",
                        log=str(cache_log),
                        quiet_dir=str(cache_quiet_dir),
                        **cache_measured,
                    )
                else:
                    outcome = "cache-failed" if args.cache_mode == "require" else "cache-failed-continuing"
                    status.record(
                        "<mathlib cache get>",
                        outcome,
                        log=str(cache_log),
                        quiet_dir=str(cache_quiet_dir),
                        exit_code=cache_code,
                    )
                    if args.cache_mode == "require":
                        print("FAILED required Mathlib cache restoration", file=sys.stderr)
                        print(
                            diagnostic_tail(cache_stdout, cache_stderr, args.tail_lines),
                            file=sys.stderr,
                        )
                        status.finish("failed", EXIT_BUILD_FAILED, failed_target="<mathlib cache get>")
                        return EXIT_BUILD_FAILED
                    print("Mathlib cache restoration failed; continuing with source build", flush=True)

                status.start_target(target, "post-cache-trace-probe")
                post_cache_probe = logs / f"{target}.post-cache.nobuild.log"
                if cache_code == 0 and spawn_and_wait(
                    probe_argv(args, [target]),
                    post_cache_probe,
                    env,
                    lean_root,
                    status.heartbeat,
                    args.heartbeat_seconds,
                ) == 0:
                    print(f"cache made {target} current; skipping source build", flush=True)
                    status.record(target, "cache-restored-current", log=str(post_cache_probe))
                    continue

            log_path = logs / f"{target}.log"
            quiet_root = logs / f"{target}.quiet" / run_id
            target_env = env.copy()
            target_env["RUN_QUIET_LOGDIR"] = str(quiet_root)
            print(f"starting {target}", flush=True)
            target_threads = 1 if target in serial_targets else args.threads
            status.start_target(target, "source-build")
            code = spawn_and_wait(
                build_argv(args, target, target_threads),
                log_path,
                target_env,
                lean_root,
                status.heartbeat,
                args.heartbeat_seconds,
            )
            quiet_dir, stdout_log, stderr_log = quiet_evidence(quiet_root)
            if code != 0:
                print(f"FAILED {target}; bounded run-quiet tail follows", file=sys.stderr)
                print(diagnostic_tail(stdout_log, stderr_log, args.tail_lines), file=sys.stderr)
                status.record(
                    target,
                    "failed",
                    log=str(log_path),
                    quiet_dir=str(quiet_dir),
                    exit_code=code,
                )
                status.finish("failed", EXIT_BUILD_FAILED, failed_target=target)
                return EXIT_BUILD_FAILED
            measured = telemetry(stderr_log)
            print(f"passed {target} {measured}", flush=True)
            status.record(
                target,
                "built",
                log=str(log_path),
                quiet_dir=str(quiet_dir),
                threads=target_threads,
                **measured,
            )

        wait_for_quiet(pgrep, args.wait_quiet_seconds, args.poll_seconds)
        gate_log = logs / "aggregate-no-build.log"
        status.start_target("<aggregate --no-build gate>", "aggregate-trace-probe")
        print("starting trace-only aggregate gate", flush=True)
        code = spawn_and_wait(
            probe_argv(args, aggregate),
            gate_log,
            env,
            lean_root,
            status.heartbeat,
            args.heartbeat_seconds,
        )
        if code != 0:
            print(f"FAILED aggregate gate; tail of {gate_log} follows", file=sys.stderr)
            print(tail(gate_log, args.tail_lines), file=sys.stderr)
            status.record("<aggregate>", "failed", log=str(gate_log), exit_code=code)
            status.finish("failed", EXIT_BUILD_FAILED, failed_target="<aggregate>")
            return EXIT_BUILD_FAILED
        status.record("<aggregate>", "gate-passed", log=str(gate_log))
        status.finish("success", EXIT_OK)
        print(f"queue complete; logs in {logs}")
        return EXIT_OK
    except Interrupted:
        print("interrupted; the queue is safe to re-run", file=sys.stderr)
        status.finish("interrupted", EXIT_INTERRUPTED)
        return EXIT_INTERRUPTED
    except Refused as error:
        print(f"lean-build-queue: {error}", file=sys.stderr)
        status.finish("refused", error.code)
        return error.code
    finally:
        lock.close()


def command_plan(args: argparse.Namespace) -> int:
    print(json.dumps(resource_plan(args), indent=2, sort_keys=True))
    return EXIT_OK


def command_detached_run(args: argparse.Namespace) -> int:
    """Launch `run` in its own session and return its durable status location."""
    lean_root = args.lean_root.expanduser().resolve()
    if not (lean_root / "lakefile.lean").is_file() and not (lean_root / "lakefile.toml").is_file():
        fail(f"{lean_root} is not a Lake package")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    requested_run_dir = args.run_dir or STATE_ROOT_DEFAULT / f"run-{stamp}-{uuid.uuid4().hex[:8]}"
    run_dir = home_state_path(requested_run_dir, "run state")
    run_fs_type, run_mount = filesystem_type(run_dir, args.mountinfo)
    if run_fs_type in {"tmpfs", "ramfs"}:
        fail(f"run state must be disk-backed; {run_dir} is on {run_fs_type} at {run_mount}")
    if run_dir.exists():
        fail(f"refusing to reuse detached run directory {run_dir}")
    run_dir.mkdir(parents=True)

    child_args = [argument for argument in sys.argv[1:] if argument != "--detach"]
    if args.run_dir is None:
        # Forward the name, not the resolved target: the child applies the same $HOME check,
        # which a resolved symlink target outside $HOME would no longer pass.
        child_args += ["--run-dir", str(requested_run_dir)]
    launcher_log = run_dir / "launcher.log"
    child_env = os.environ.copy()
    child_env["PWD"] = str(lean_root)
    child_env[CALLER_CWD_ENV] = os.getcwd()
    with launcher_log.open("wb") as log:
        try:
            child = subprocess.Popen(
                [sys.executable, str(Path(__file__).resolve()), *child_args],
                cwd=lean_root,
                env=child_env,
                stdin=subprocess.DEVNULL,
                stdout=log,
                stderr=subprocess.STDOUT,
                start_new_session=True,
            )
        except OSError as error:
            fail(f"cannot start detached queue: {error}")

    atomic_write_json(
        run_dir / "detached.json",
        {
            "format": 1,
            "launcher_pid": child.pid,
            "launched_utc": utc_now(),
            "lean_root": str(lean_root),
            "run_dir": str(run_dir),
            "launcher_log": str(launcher_log),
        },
    )
    print(f"detached pid: {child.pid}")
    print(f"run dir:      {run_dir}")
    print(f"status:       {Path(__file__).resolve()} status {run_dir}")
    return EXIT_OK


def command_pack(args: argparse.Namespace) -> int:
    """Create a disk-backed Lake artifact archive without racing another build."""
    lean_root = args.lean_root.expanduser().resolve()
    if not (lean_root / "lakefile.lean").is_file() and not (lean_root / "lakefile.toml").is_file():
        fail(f"{lean_root} is not a Lake package")
    destination = args.destination.expanduser().resolve()
    home = Path.home().resolve()
    if not destination.is_relative_to(home):
        fail(f"artifact archive must be disk-backed under {home}, not {destination}")
    fs_type, mount = filesystem_type(destination, args.mountinfo)
    if fs_type in {"tmpfs", "ramfs"}:
        fail(f"artifact archive must be disk-backed; {destination} is on {fs_type} at {mount}")
    if destination.exists():
        fail(f"refusing to overwrite existing artifact archive {destination}")
    destination.parent.mkdir(parents=True, exist_ok=True)

    pgrep = shutil.which(args.pgrep_binary)
    if pgrep is None:
        fail(f"{args.pgrep_binary} is unavailable; cannot check for a live foreign build")
    lock_file = (
        args.lock_file or STATE_ROOT_DEFAULT / "locks" / f"{lock_slug(lean_root)}.lock"
    ).expanduser().resolve()
    run_id = f"pack-{datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')}-{uuid.uuid4().hex[:8]}"
    lock = acquire_lock(lock_file, run_id, ["<lake pack>"])
    try:
        wait_for_quiet(pgrep, 0, 60)
        quiet_root = destination.parent / ".lean-pack-logs" / run_id
        env = os.environ.copy()
        env["RUN_QUIET_LOGDIR"] = str(quiet_root)
        inner = [
            args.nix_binary,
            "develop",
            "--command",
            "lake",
            "pack",
            str(destination),
        ]
        try:
            result = subprocess.run(
                [args.run_quiet_binary, shlex.join(inner)],
                cwd=lean_root,
                env=env,
                capture_output=True,
                text=True,
                check=False,
            )
        except OSError as error:
            fail(f"cannot start {args.run_quiet_binary}: {error}")
        if result.stdout:
            print(result.stdout, end="")
        if result.stderr:
            print(result.stderr, end="", file=sys.stderr)
        if result.returncode != 0:
            return EXIT_BUILD_FAILED
        if not destination.is_file():
            fail(f"lake pack reported success but did not create {destination}")
        print(f"artifact archive: {destination}")
        return EXIT_OK
    finally:
        lock.close()


def command_update_lock(args: argparse.Namespace) -> int:
    """Refresh one Lake dependency lock under the shared build-owner guard."""
    lean_root = args.lean_root.expanduser().resolve()
    if not (lean_root / "lakefile.lean").is_file() and not (lean_root / "lakefile.toml").is_file():
        fail(f"{lean_root} is not a Lake package")
    pgrep = shutil.which(args.pgrep_binary)
    if pgrep is None:
        fail(f"{args.pgrep_binary} is unavailable; cannot check for a live foreign build")
    lock_file = (
        args.lock_file or STATE_ROOT_DEFAULT / "locks" / f"{lock_slug(lean_root)}.lock"
    ).expanduser().resolve()
    run_id = f"update-{datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')}-{uuid.uuid4().hex[:8]}"
    lock = acquire_lock(lock_file, run_id, [f"<lake update {args.package}>"])
    try:
        wait_for_quiet(pgrep, 0, 60)
        if args.local_source is not None:
            local_source = args.local_source.expanduser().resolve()
            dependency_checkout = lean_root / ".lake" / "packages" / args.package
            if not (local_source / ".git").exists():
                fail(f"local dependency source is not a Git checkout: {local_source}")
            if not (dependency_checkout / ".git").exists():
                fail(f"Lake dependency checkout is missing: {dependency_checkout}")
            fetched = subprocess.run(
                ["git", "fetch", "--no-tags", str(local_source), "HEAD"],
                cwd=dependency_checkout,
                capture_output=True,
                text=True,
                check=False,
            )
            if fetched.returncode != 0:
                if fetched.stderr:
                    print(fetched.stderr, end="", file=sys.stderr)
                return EXIT_BUILD_FAILED
        quiet_root = STATE_ROOT_DEFAULT / "updates" / run_id
        quiet_root.mkdir(parents=True, exist_ok=False)
        env = os.environ.copy()
        env["RUN_QUIET_LOGDIR"] = str(quiet_root)
        inner = [args.nix_binary, "develop", "--command", "lake", "update", args.package]
        result = subprocess.run(
            [args.run_quiet_binary, shlex.join(inner)],
            cwd=lean_root,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        if result.stdout:
            print(result.stdout, end="")
        if result.stderr:
            print(result.stderr, end="", file=sys.stderr)
        return EXIT_OK if result.returncode == 0 else EXIT_BUILD_FAILED
    finally:
        lock.close()


def command_regenerate(args: argparse.Namespace) -> int:
    """Run a package's explicit source-producing app under the build-owner guard."""
    lean_root = args.lean_root.expanduser().resolve()
    if not (lean_root / "lakefile.lean").is_file() and not (lean_root / "lakefile.toml").is_file():
        fail(f"{lean_root} is not a Lake package")
    if not (lean_root / "flake.nix").is_file():
        fail(f"{lean_root} has no flake.nix")
    pgrep = shutil.which(args.pgrep_binary)
    if pgrep is None:
        fail(f"{args.pgrep_binary} is unavailable; cannot check for a live foreign build")
    lock_file = (
        args.lock_file or STATE_ROOT_DEFAULT / "locks" / f"{lock_slug(lean_root)}.lock"
    ).expanduser().resolve()
    app = args.app
    app_args = list(args.app_args)
    if app_args[:1] == ["--"]:
        app_args = app_args[1:]
    run_id = (
        f"{app}-{datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')}-"
        f"{uuid.uuid4().hex[:8]}"
    )
    run_dir = getattr(args, "run_dir", None)
    if run_dir is not None:
        run_dir = run_dir.expanduser().resolve()
        if run_dir.exists() and not (run_dir / "detached.json").is_file():
            fail(f"refusing to reuse non-detached regeneration state {run_dir}")
        run_dir.mkdir(parents=True, exist_ok=True)
        atomic_write_json(
            run_dir / "status.json",
            {"format": 1, "run_id": run_id, "state": "running", "app": app,
             "started_utc": utc_now(), "lean_root": str(lean_root)},
        )
    lock = acquire_lock(lock_file, run_id, [f"<nix run .#{app}>"])
    try:
        wait_for_quiet(pgrep, 0, 60)
        quiet_root = STATE_ROOT_DEFAULT / "regenerations" / run_id
        quiet_root.mkdir(parents=True, exist_ok=False)
        env = os.environ.copy()
        env["RUN_QUIET_LOGDIR"] = str(quiet_root)
        inner = [args.nix_binary, "run", f"path:.#{app}"]
        if app_args:
            inner.extend(["--", *app_args])
        result = subprocess.run(
            [args.run_quiet_binary, shlex.join(inner)],
            cwd=lean_root,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        if result.stdout:
            print(result.stdout, end="")
        if result.stderr:
            print(result.stderr, end="", file=sys.stderr)
        exit_code = EXIT_OK if result.returncode == 0 else EXIT_BUILD_FAILED
        if run_dir is not None:
            atomic_write_json(
                run_dir / "status.json",
                {"format": 1, "run_id": run_id,
                 "state": "success" if exit_code == EXIT_OK else "failed", "app": app,
                 "started_utc": utc_now(), "finished_utc": utc_now(),
                 "lean_root": str(lean_root), "exit_code": exit_code},
            )
        return exit_code
    finally:
        lock.close()


def command_detached_regenerate(args: argparse.Namespace) -> int:
    """Launch a guarded source transaction in a durable detached session."""
    lean_root = args.lean_root.expanduser().resolve()
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    run_dir = home_state_path(
        STATE_ROOT_DEFAULT / "regenerations" / f"{args.app}-{stamp}-{uuid.uuid4().hex[:8]}",
        "regeneration state",
    )
    run_dir.mkdir(parents=True)
    child_args = [argument for argument in sys.argv[1:] if argument != "--detach"]
    separator = child_args.index("--") if "--" in child_args else len(child_args)
    child_args[separator:separator] = ["--run-dir", str(run_dir)]
    launcher_log = run_dir / "launcher.log"
    with launcher_log.open("wb") as log:
        child = subprocess.Popen(
            [sys.executable, str(Path(__file__).resolve()), *child_args], cwd=lean_root,
            env={**os.environ, "PWD": str(lean_root), CALLER_CWD_ENV: os.getcwd()},
            stdin=subprocess.DEVNULL,
            stdout=log, stderr=subprocess.STDOUT, start_new_session=True,
        )
    atomic_write_json(run_dir / "detached.json", {
        "format": 1, "launcher_pid": child.pid, "launched_utc": utc_now(),
        "lean_root": str(lean_root), "run_dir": str(run_dir), "launcher_log": str(launcher_log),
    })
    print(f"detached pid: {child.pid}")
    print(f"run dir:      {run_dir}")
    return EXIT_OK


def command_verify(args: argparse.Namespace) -> int:
    """Run a package's read-only verification app under the build-owner guard."""
    lean_root = args.lean_root.expanduser().resolve()
    if not (lean_root / "lakefile.lean").is_file() and not (lean_root / "lakefile.toml").is_file():
        fail(f"{lean_root} is not a Lake package")
    if not (lean_root / "flake.nix").is_file():
        fail(f"{lean_root} has no flake.nix")
    archive = args.archive.expanduser().resolve()
    home = Path.home().resolve()
    if not archive.is_relative_to(home) or not archive.is_file():
        fail(f"artifact archive must be an existing disk-backed file under {home}: {archive}")
    fs_type, mount = filesystem_type(archive, args.mountinfo)
    if fs_type in {"tmpfs", "ramfs"}:
        fail(f"artifact archive must be disk-backed; {archive} is on {fs_type} at {mount}")
    local_sources = (args.finitegeom_source, args.certificate_source)
    if any(source is not None for source in local_sources) and not all(
        source is not None for source in local_sources
    ):
        fail("--finitegeom-source and --certificate-source must be supplied together")
    resolved_sources: list[Path] = []
    for source in local_sources:
        if source is None:
            continue
        resolved = source.expanduser().resolve()
        if not (resolved / ".git").exists():
            fail(f"local verification source is not a Git checkout: {resolved}")
        resolved_sources.append(resolved)
    pgrep = shutil.which(args.pgrep_binary)
    if pgrep is None:
        fail(f"{args.pgrep_binary} is unavailable; cannot check for a live foreign build")
    lock_file = (
        args.lock_file or STATE_ROOT_DEFAULT / "locks" / f"{lock_slug(lean_root)}.lock"
    ).expanduser().resolve()
    run_id = f"verify-{datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')}-{uuid.uuid4().hex[:8]}"
    lock = acquire_lock(lock_file, run_id, ["<nix run .#verify>"])
    try:
        wait_for_quiet(pgrep, 0, 60)
        quiet_root = STATE_ROOT_DEFAULT / "verifications" / run_id
        quiet_root.mkdir(parents=True, exist_ok=False)
        env = os.environ.copy()
        env["RUN_QUIET_LOGDIR"] = str(quiet_root)
        inner = [args.nix_binary, "run", "path:.#verify", "--", str(archive)]
        inner.extend(str(source) for source in resolved_sources)
        result = subprocess.run(
            [args.run_quiet_binary, shlex.join(inner)],
            cwd=lean_root,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        if result.stdout:
            print(result.stdout, end="")
        if result.stderr:
            print(result.stderr, end="", file=sys.stderr)
        return EXIT_OK if result.returncode == 0 else EXIT_BUILD_FAILED
    finally:
        lock.close()


def command_restore(args: argparse.Namespace) -> int:
    """Restore a disk-backed Lake artifact archive under the owner guard."""
    lean_root = args.lean_root.expanduser().resolve()
    if not (lean_root / "lakefile.lean").is_file() and not (lean_root / "lakefile.toml").is_file():
        fail(f"{lean_root} is not a Lake package")
    archive = args.archive.expanduser().resolve()
    home = Path.home().resolve()
    if not archive.is_relative_to(home) or not archive.is_file():
        fail(f"artifact archive must be an existing disk-backed file under {home}: {archive}")
    fs_type, mount = filesystem_type(archive, args.mountinfo)
    if fs_type in {"tmpfs", "ramfs"}:
        fail(f"artifact archive must be disk-backed; {archive} is on {fs_type} at {mount}")
    pgrep = shutil.which(args.pgrep_binary)
    if pgrep is None:
        fail(f"{args.pgrep_binary} is unavailable; cannot check for a live foreign build")
    lock_file = (
        args.lock_file or STATE_ROOT_DEFAULT / "locks" / f"{lock_slug(lean_root)}.lock"
    ).expanduser().resolve()
    run_id = f"restore-{datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')}-{uuid.uuid4().hex[:8]}"
    lock = acquire_lock(lock_file, run_id, ["<lake unpack>"])
    try:
        wait_for_quiet(pgrep, 0, 60)
        quiet_root = STATE_ROOT_DEFAULT / "restores" / run_id
        quiet_root.mkdir(parents=True, exist_ok=False)
        env = os.environ.copy()
        env["RUN_QUIET_LOGDIR"] = str(quiet_root)
        inner = [args.nix_binary, "develop", "--command", "lake", "unpack", str(archive)]
        result = subprocess.run(
            [args.run_quiet_binary, shlex.join(inner)],
            cwd=lean_root,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        if result.stdout:
            print(result.stdout, end="")
        if result.stderr:
            print(result.stderr, end="", file=sys.stderr)
        if result.returncode == 0:
            print(f"artifact archive restored: {archive}")
            return EXIT_OK
        return EXIT_BUILD_FAILED
    finally:
        lock.close()


def lock_holder(lock_file: Path) -> dict[str, Any] | None:
    """Report the lock's contents when it is held, or None when nobody holds it.

    Filesystem-based, so it works from an agent sandbox whose PID namespace hides the host's
    processes and makes a `pgrep`/`kill -0` liveness check unreliable.
    """
    if not lock_file.is_file():
        return None
    try:
        stream = lock_file.open("a+")
    except OSError:
        return None
    with stream:
        try:
            fcntl.flock(stream.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            stream.seek(0)
            try:
                data = json.loads(stream.read() or "{}")
            except json.JSONDecodeError:
                return {}
            return data if isinstance(data, dict) else {}
        fcntl.flock(stream.fileno(), fcntl.LOCK_UN)
        return None


def exact_descendant_activity(
    root_pid: int, lean_root: Path, proc_root: Path = Path("/proc")
) -> dict[str, Any] | None:
    """Report the deepest live process below one recorded owner PID.

    Linux records children against the thread that spawned them, so inspect every
    `/proc/<pid>/task/<tid>/children` file rather than only the process leader.
    This is an exact ancestry walk; it never searches the host process table.
    """
    pending = [(root_pid, 0)]
    seen: set[int] = set()
    candidates: list[dict[str, Any]] = []
    while pending and len(seen) < 256:
        pid, depth = pending.pop(0)
        if pid in seen:
            continue
        seen.add(pid)
        process_dir = proc_root / str(pid)
        try:
            command = process_dir.joinpath("comm").read_text().strip()
            argv = [
                part.decode(errors="replace")
                for part in process_dir.joinpath("cmdline").read_bytes().split(b"\0")
                if part
            ]
            child_ids: set[int] = set()
            for task_dir in process_dir.joinpath("task").iterdir():
                try:
                    child_ids.update(
                        int(value) for value in task_dir.joinpath("children").read_text().split()
                    )
                except (FileNotFoundError, ProcessLookupError, ValueError):
                    continue
        except (FileNotFoundError, ProcessLookupError, PermissionError):
            continue

        activity: dict[str, Any] = {
            "pid": pid,
            "depth": depth,
            "command": command,
            "argv": argv[:12],
        }
        try:
            activity["oom_score_adj"] = int(
                process_dir.joinpath("oom_score_adj").read_text().strip()
            )
        except (FileNotFoundError, ProcessLookupError, PermissionError, ValueError):
            pass
        if command == "lean":
            source = next((value for value in argv[1:] if value.endswith(".lean")), None)
            if source is not None:
                source_path = Path(source)
                try:
                    activity["module_path"] = str(source_path.relative_to(lean_root))
                except ValueError:
                    activity["module_path"] = str(source_path)
        candidates.append(activity)
        pending.extend((child, depth + 1) for child in sorted(child_ids))

    if not candidates:
        return None
    lean = [entry for entry in candidates if entry["command"] == "lean"]
    return max(lean or candidates, key=lambda entry: (entry["depth"], entry["pid"]))


TERMINAL_STATES = {"success", "failed", "refused", "interrupted"}

STATE_EXIT_CODES = {
    "success": EXIT_OK,
    "failed": EXIT_BUILD_FAILED,
    "refused": EXIT_REFUSED,
    "interrupted": EXIT_INTERRUPTED,
    "abandoned": EXIT_ABANDONED,
    "failed-before-status": EXIT_INVALID,
}


def classify(status: dict[str, Any], manifest: dict[str, Any]) -> str:
    """Name a run's state, promoting a dead owner's stale `running` to `abandoned`.

    A terminal status is written on exit and on SIGINT/SIGTERM, and always before the lock is
    released, so a non-terminal state with the lock gone means the process died without
    writing one.  The lock is an open file description that the kernel releases even on an OOM
    kill, so its absence is evidence rather than inference.  This is the single definition of
    the rule; every command that reports a state calls it.
    """
    state = status.get("state")
    if state in TERMINAL_STATES:
        return str(state)
    lock_path = manifest.get("lock_file")
    if not isinstance(lock_path, str) or not lock_path:
        return str(state) if state else "unknown"
    holder = lock_holder(Path(lock_path))
    if holder is None or holder.get("run_id") != status.get("run_id"):
        status["note"] = "no live owner holds the lock; the run died without a terminal status"
        return "abandoned"
    return str(state) if state else "unknown"


def launcher_is_live(run_dir: Path) -> bool | None:
    """Whether a detached launcher is still alive; None when there is no launcher record.

    Filesystem-based, so it does not search the process table.  The launcher is this
    process's own descendant, so its PID is meaningful in this namespace.
    """
    detached = read_json(run_dir / "detached.json")
    if detached is None:
        return None
    pid = detached.get("launcher_pid")
    if not isinstance(pid, int):
        return None
    return Path(f"/proc/{pid}").exists()


def settled_state(run_dir: Path) -> tuple[str | None, dict[str, Any] | None]:
    """Return a run's terminal state, or `(None, status)` while it is still going.

    A run refused before it could create its status file — an invalid target name, an
    exhausted lock wait, a rejected resource profile — leaves a launcher log and nothing
    else.  Reporting that as "not settled yet" would make the caller wait out its whole
    window and then call a failure a success, so a dead launcher with no status file is
    itself a terminal state.
    """
    status = read_json(run_dir / "status.json")
    if status is None:
        if launcher_is_live(run_dir) is False:
            return "failed-before-status", None
        return None, None
    manifest = read_json(run_dir / "manifest.json") or {}
    state = classify(status, manifest)
    if state in TERMINAL_STATES or state == "abandoned":
        return state, status
    return None, status


SENTINEL_LOGS = {"<aggregate>": "aggregate-no-build.log", "<mathlib cache get>": "mathlib-cache-get.log"}


def first_error_lines(run_dir: Path, status: dict[str, Any] | None, limit: int) -> list[str]:
    """Pull the earliest Lean errors out of a failed run.

    The caller should never have to open a log to learn why a build failed.  The full build
    output is read before the quiet wrapper's own summary, because that summary carries only
    a tail preview: reading it first would report the last errors, and for a Lean failure the
    first error is the one that matters and the rest are usually cascade.  Failures that
    happen before any target starts, such as an invalid target name or an exhausted lock
    wait, are only in the launcher log, which is the final fallback.
    """
    if limit <= 0:
        return []
    logs = run_dir / "logs"
    candidates: list[Path] = []
    failed = (status or {}).get("failed_target")
    if isinstance(failed, str):
        if failed in SENTINEL_LOGS:
            candidates.append(logs / SENTINEL_LOGS[failed])
        elif not failed.startswith("<"):
            candidates.extend(sorted(logs.glob(f"{failed}.quiet/*/*/stdout.log")))
            candidates.extend(sorted(logs.glob(f"{failed}.quiet/*/*/stderr.log")))
            candidates.append(logs / f"{failed}.log")
    candidates.append(run_dir / "launcher.log")
    found: list[str] = []
    for path in candidates:
        if not path.is_file():
            continue
        try:
            text = path.read_text(errors="replace")
        except OSError:
            continue
        for line in text.splitlines():
            stripped = line.strip()
            if not stripped:
                continue
            if "error:" in stripped or stripped.startswith(("error", "lean-build-queue:")):
                if stripped not in found:
                    found.append(stripped[:400])
                if len(found) >= limit:
                    return found
        if found:
            return found
    return found


def render_envelope(run_dir: Path, state: str, status: dict[str, Any] | None, errors: int) -> None:
    """Print one bounded completion envelope: outcome, per-target results, first errors."""
    status = status or {}
    print(f"state:   {state}")
    print(f"run dir: {run_dir}")
    if status.get("run_id"):
        print(f"run_id:  {status['run_id']}")
    for entry in status.get("results", []):
        wall = entry.get("wall_clock", "")
        rss = entry.get("max_rss_kbytes", "")
        suffix = f"  {wall} wall, {rss} kB peak" if wall else ""
        print(f"  {str(entry.get('outcome')):16} {entry.get('target')}{suffix}")
    if status.get("failed_target"):
        print(f"failed:  {status['failed_target']}")
    if status.get("note"):
        print(f"note:    {status['note']}")
    if state != "success":
        for line in first_error_lines(run_dir, status, errors):
            print(f"  ! {line}")


def wait_for_terminal(
    run_dir: Path, timeout_seconds: int, poll_seconds: int = 2
) -> tuple[str | None, dict[str, Any] | None]:
    """Block until a run settles or the caller's deadline passes.

    The deadline is the caller's alone: reaching it neither stops, resubmits, nor alters the
    run, so a timed-out wait can always be resumed against the same run directory.
    """
    deadline = time.monotonic() + timeout_seconds
    while True:
        state, status = settled_state(run_dir)
        if state is not None:
            return state, status
        if time.monotonic() >= deadline:
            return None, status
        _sleep(min(poll_seconds, max(1, int(deadline - time.monotonic()))))


def command_lock(args: argparse.Namespace) -> int:
    """Name the current build owner without taking the lock or searching the process table.

    Informational only.  It is not a reservation: a build may start immediately after this
    returns, so the protection against two concurrent builds remains the atomic acquisition
    inside `run`, never a check performed beforehand.
    """
    lean_root = args.lean_root.expanduser().resolve()
    lock_file = args.lock_file or STATE_ROOT_DEFAULT / "locks" / f"{lock_slug(lean_root)}.lock"
    holder = lock_holder(lock_file.expanduser().resolve())
    if args.json:
        print(json.dumps({"held": holder is not None, "owner": holder}, indent=2, sort_keys=True))
        return EXIT_OK if holder is None else EXIT_REFUSED
    if holder is None:
        print("build owner: free")
        return EXIT_OK
    targets = holder.get("targets") or []
    print(f"build owner: held since {holder.get('since')} by run {holder.get('run_id')}")
    print(f"  pid {holder.get('pid')}  targets: {', '.join(str(t) for t in targets) or 'unknown'}")
    print("  informational only; `build` queues behind this owner rather than refusing")
    return EXIT_REFUSED


def command_await(args: argparse.Namespace) -> int:
    """Block in the foreground on one run and print exactly one completion envelope.

    Intended for a caller that cannot poll: one command, one bounded result.  Read-only —
    it never stops, resets, or resubmits the run it watches.
    """
    run_dir = args.run_dir.expanduser().resolve()
    if not (run_dir / "status.json").is_file() and not (run_dir / "detached.json").is_file():
        fail(f"no readable run state in {run_dir}")
    try:
        state, status = wait_for_terminal(run_dir, args.timeout)
    except KeyboardInterrupt:
        print()
        print("state:   wait cancelled; the run is untouched and still owns the lock")
        print(f"run dir: {run_dir}")
        return EXIT_TIMED_OUT
    if state is None:
        print(f"state:   still running after {args.timeout}s")
        print(f"run dir: {run_dir}")
        print("the run is untouched; wait again on the same directory to resume")
        return EXIT_TIMED_OUT
    render_envelope(run_dir, state, status, args.error_lines)
    return STATE_EXIT_CODES.get(state, EXIT_BUILD_FAILED)


def command_build(args: argparse.Namespace) -> int:
    """Build targets with no prior decision required of the caller.

    This is the front door.  It queues behind another build owner instead of refusing,
    waits in the foreground for as long as the caller allows, prints the outcome and the
    first errors itself, and, when a build outlasts that window, prints the single command
    that resumes the wait.  A caller never has to ask whether the tree is free, never has
    to discover a failure later, and never has to open a log to see the first error.
    """
    # Choose the run directory here rather than scraping it from the child's display output:
    # the parent must know the path even when the child dies before printing anything.
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    # Validate here so a bad run directory is refused before anything is spawned, but forward the
    # name rather than the resolved target, which the child's own $HOME check would refuse.
    requested_run_dir = args.run_dir or STATE_ROOT_DEFAULT / f"run-{stamp}-{uuid.uuid4().hex[:8]}"
    run_dir = home_state_path(requested_run_dir, "run state")

    forwarded = [
        "run",
        *args.targets,
        "--profile",
        args.profile,
        "--threads",
        str(args.threads),
        # These are two different waits.  The lock wait queues behind another build owner and
        # holds nothing meanwhile; the quiet wait blocks once per target *while already holding
        # the lock*, so a large value there would idle the whole machine's build slot.
        "--wait-lock-seconds",
        str(args.lock_wait),
        "--wait-quiet-seconds",
        str(args.quiet_wait),
        "--run-dir",
        str(requested_run_dir),
        "--detach",
    ]
    if args.cores is not None:
        forwarded += ["--cores", args.cores]
    if args.lean_root is not None:
        forwarded += ["--lean-root", str(args.lean_root)]
    if args.aggregate:
        forwarded += ["--aggregate", *args.aggregate]
    if args.serial_first:
        forwarded += ["--serial-first", *args.serial_first]
    if args.cache_mode is not None:
        forwarded += ["--cache-mode", args.cache_mode]
    if args.lock_file is not None:
        forwarded += ["--lock-file", str(args.lock_file)]
    forwarded += args.run_arg

    lean_root = (args.lean_root or LEAN_ROOT_DEFAULT).expanduser().resolve()
    lock_file = (
        args.lock_file or STATE_ROOT_DEFAULT / "locks" / f"{lock_slug(lean_root)}.lock"
    ).expanduser().resolve()
    holder = lock_holder(lock_file)
    if holder is not None:
        print(
            f"another owner held the lock at submission: run {holder.get('run_id')} "
            f"(since {holder.get('since')}); this build queues behind it",
            flush=True,
        )

    launch = subprocess.run(
        [sys.executable, str(Path(__file__).resolve()), *forwarded],
        capture_output=True,
        text=True,
        check=False,
    )
    if launch.returncode != EXIT_OK:
        detail = launch.stderr.strip() or launch.stdout.strip() or "no diagnostic"
        fail(f"could not start the build: {detail}")

    try:
        state, status = wait_for_terminal(run_dir, args.foreground)
    except KeyboardInterrupt:
        # The wait is the caller's, but the build is not: it keeps running and keeps the lock.
        print()
        print(f"state:   wait cancelled; the build is still running and still owns the lock")
        print(f"run dir: {run_dir}")
        print(f"resume:  {Path(__file__).resolve()} await {run_dir}")
        return EXIT_TIMED_OUT
    if state is None:
        print(f"state:   still running after {args.foreground}s")
        print(f"run dir: {run_dir}")
        print(f"resume:  {Path(__file__).resolve()} await {run_dir}")
        return EXIT_OK
    render_envelope(run_dir, state, status, args.error_lines)
    return STATE_EXIT_CODES.get(state, EXIT_BUILD_FAILED)


def command_status(args: argparse.Namespace) -> int:
    run_dir = args.run_dir.expanduser().resolve()
    status = read_json(run_dir / "status.json")
    if status is None:
        fail(f"no readable status.json in {run_dir}")
    manifest = read_json(run_dir / "manifest.json") or {}

    state = classify(status, manifest)
    if state != status.get("state"):
        status["state"] = state
    if state not in TERMINAL_STATES and state != "abandoned":
        pid = status.get("pid")
        lean_root_value = manifest.get("lean_root")
        if isinstance(pid, int) and isinstance(lean_root_value, str):
            active = exact_descendant_activity(pid, Path(lean_root_value))
            if active is not None:
                status["active_process"] = active

    if args.json:
        print(json.dumps(status, indent=2, sort_keys=True))
        return EXIT_OK

    print(f"run_id:  {status.get('run_id')}")
    print(f"state:   {state}")
    print(f"started: {status.get('started_utc')}  heartbeat: {status.get('heartbeat_utc')}")
    if status.get("current_target"):
        print(f"current: {status['current_target']}")
    if status.get("phase"):
        print(f"phase:   {status['phase']}")
    active = status.get("active_process")
    if isinstance(active, dict):
        detail = active.get("module_path") or active.get("command")
        suffix = ""
        if "oom_score_adj" in active:
            suffix = f"  choom={active['oom_score_adj']}"
        print(f"active:  pid={active.get('pid')} {detail}{suffix}")
    for entry in status.get("results", []):
        extra = entry.get("wall_clock", "")
        rss = entry.get("max_rss_kbytes", "")
        suffix = f"  {extra} wall, {rss} kB peak" if extra else ""
        print(f"  {entry.get('outcome'):16} {entry.get('target')}{suffix}")
    if status.get("failed_target"):
        print(f"failed:  {status['failed_target']}")
    if status.get("note"):
        print(f"note:    {status['note']}")
    return EXIT_OK


def positive_int(value: str) -> int:
    parsed = int(value)
    if parsed <= 0:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return parsed


def nonnegative_int(value: str) -> int:
    parsed = int(value)
    if parsed < 0:
        raise argparse.ArgumentTypeError("must be a nonnegative integer")
    return parsed


def oom_adjust(value: str) -> int:
    parsed = int(value)
    if not -1000 <= parsed <= 1000:
        raise argparse.ArgumentTypeError("must be between -1000 and 1000")
    return parsed


def add_resource_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--threads",
        type=positive_int,
        default=1,
        help="LEAN_NUM_THREADS; bounded by the selected measured resource profile",
    )
    parser.add_argument("--profile", default="single", help="named profile from --profile-file")
    parser.add_argument("--profile-file", type=Path, default=PROFILE_FILE_DEFAULT)
    parser.add_argument("--meminfo", type=Path, default=Path("/proc/meminfo"), help=argparse.SUPPRESS)
    parser.add_argument(
        "--mountinfo", type=Path, default=MOUNTINFO_DEFAULT, help=argparse.SUPPRESS
    )
    parser.add_argument("--tmp-path", type=Path, default=Path("/tmp"), help=argparse.SUPPRESS)
    parser.add_argument("--tmp-used-mib", type=nonnegative_int, default=None, help=argparse.SUPPRESS)


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    subparsers = result.add_subparsers(dest="command", required=True)

    run = subparsers.add_parser("run", help="build an explicit target queue under one owner lock")
    run.add_argument("targets", nargs="+", help="Lean modules to build, in order")
    run.add_argument(
        "--serial-first",
        action="append",
        default=[],
        metavar="MODULE",
        help="build a heavy shared dependency first with one thread; repeat as needed",
    )
    run.add_argument("--lean-root", type=Path, default=LEAN_ROOT_DEFAULT)
    run.add_argument(
        "--run-dir",
        type=Path,
        default=None,
        help="durable run state; must be named under $HOME (a home symlink to an owned disk is resolved once)",
    )
    run.add_argument("--lock-file", type=Path, default=None)
    run.add_argument("--aggregate", nargs="+", default=None, help="final trace-only gate (default: the targets)")
    run.add_argument("--cores", default=None, help="taskset CPU list, e.g. 20-23")
    add_resource_arguments(run)
    run.add_argument("--choom-adjust", type=oom_adjust, default=1000)
    run.add_argument(
        "--cache-mode",
        choices=("auto", "require", "off"),
        default="auto",
        help=(
            "restore the Mathlib binary cache once before the first stale source build; "
            "auto continues from source on cache failure, require fails, off disables"
        ),
    )
    run.add_argument(
        "--heartbeat-seconds",
        type=positive_int,
        default=10,
        help=argparse.SUPPRESS,
    )
    run.add_argument(
        "--wait-quiet-seconds",
        type=nonnegative_int,
        default=0,
        help="how long to queue behind a foreign Lean build (default: refuse immediately)",
    )
    run.add_argument(
        "--wait-lock-seconds",
        type=nonnegative_int,
        default=None,
        help=(
            "seconds to queue behind another build owner; defaults to --wait-quiet-seconds, "
            "which otherwise governs both this and the foreign-quiet wait"
        ),
    )
    run.add_argument("--poll-seconds", type=positive_int, default=60)
    run.add_argument("--tail-lines", type=nonnegative_int, default=80)
    run.add_argument("--nix-binary", default="nix")
    run.add_argument("--time-binary", default="/usr/bin/time", help="GNU time, for per-target telemetry")
    run.add_argument("--taskset-binary", default="taskset")
    run.add_argument("--choom-binary", default="choom")
    run.add_argument("--pgrep-binary", default="pgrep")
    run.add_argument("--run-quiet-binary", default=str(Path.home() / ".claude/bin/run-quiet"))
    run.add_argument(
        "--detach",
        action="store_true",
        help="launch an unattended queue process; status.json records its terminal exit state",
    )
    run.set_defaults(
        function=lambda args: command_detached_run(args) if args.detach else command_run(args)
    )

    plan = subparsers.add_parser("plan", help="validate and print a resource plan; never runs Lake")
    add_resource_arguments(plan)
    plan.set_defaults(function=command_plan)

    pack = subparsers.add_parser("pack", help="quietly create a disk-backed lake pack archive")
    pack.add_argument("destination", type=Path)
    pack.add_argument("--lean-root", type=Path, default=LEAN_ROOT_DEFAULT)
    pack.add_argument("--lock-file", type=Path, default=None)
    pack.add_argument("--mountinfo", type=Path, default=MOUNTINFO_DEFAULT, help=argparse.SUPPRESS)
    pack.add_argument("--nix-binary", default="nix")
    pack.add_argument("--pgrep-binary", default="pgrep")
    pack.add_argument("--run-quiet-binary", default=str(Path.home() / ".claude/bin/run-quiet"))
    pack.set_defaults(function=command_pack)

    update_lock = subparsers.add_parser(
        "update-lock", help="refresh one Lake dependency lock under the owner guard"
    )
    update_lock.add_argument("package", help="exact Lake dependency name")
    update_lock.add_argument("--lean-root", type=Path, default=LEAN_ROOT_DEFAULT)
    update_lock.add_argument(
        "--local-source",
        type=Path,
        help="prefetch an unpublished revision from this exact local Git checkout",
    )
    update_lock.add_argument("--lock-file", type=Path, default=None)
    update_lock.add_argument("--nix-binary", default="nix")
    update_lock.add_argument("--pgrep-binary", default="pgrep")
    update_lock.add_argument(
        "--run-quiet-binary", default=str(Path.home() / ".claude/bin/run-quiet")
    )
    update_lock.set_defaults(function=command_update_lock)

    regenerate = subparsers.add_parser(
        "regenerate", help="run a package source-producing app under the owner guard"
    )
    regenerate.add_argument("--lean-root", type=Path, default=LEAN_ROOT_DEFAULT)
    regenerate.add_argument("--lock-file", type=Path, default=None)
    regenerate.add_argument("--nix-binary", default="nix")
    regenerate.add_argument("--pgrep-binary", default="pgrep")
    regenerate.add_argument(
        "--run-quiet-binary", default=str(Path.home() / ".claude/bin/run-quiet")
    )
    regenerate.add_argument(
        "--app",
        choices=("regenerate", "materialize"),
        default="regenerate",
        help="flake app to run; source-producing apps remain separate from verification",
    )
    regenerate.add_argument(
        "--detach", action="store_true",
        help="run the guarded source transaction in a durable detached session",
    )
    regenerate.add_argument("--run-dir", type=Path, default=None, help=argparse.SUPPRESS)
    regenerate.add_argument(
        "app_args",
        nargs=argparse.REMAINDER,
        help="arguments after -- are passed to the selected flake app",
    )
    regenerate.set_defaults(
        function=lambda args: command_detached_regenerate(args) if args.detach else command_regenerate(args)
    )

    verify = subparsers.add_parser(
        "verify", help="run the package verification app under the owner guard"
    )
    verify.add_argument("archive", type=Path)
    verify.add_argument("--finitegeom-source", type=Path)
    verify.add_argument("--certificate-source", type=Path)
    verify.add_argument("--lean-root", type=Path, default=LEAN_ROOT_DEFAULT)
    verify.add_argument("--lock-file", type=Path, default=None)
    verify.add_argument("--mountinfo", type=Path, default=MOUNTINFO_DEFAULT, help=argparse.SUPPRESS)
    verify.add_argument("--nix-binary", default="nix")
    verify.add_argument("--pgrep-binary", default="pgrep")
    verify.add_argument(
        "--run-quiet-binary", default=str(Path.home() / ".claude/bin/run-quiet")
    )
    verify.set_defaults(function=command_verify)

    restore = subparsers.add_parser(
        "restore", help="restore a disk-backed Lake pack under the owner guard"
    )
    restore.add_argument("archive", type=Path)
    restore.add_argument("--lean-root", type=Path, default=LEAN_ROOT_DEFAULT)
    restore.add_argument("--lock-file", type=Path, default=None)
    restore.add_argument("--mountinfo", type=Path, default=MOUNTINFO_DEFAULT, help=argparse.SUPPRESS)
    restore.add_argument("--nix-binary", default="nix")
    restore.add_argument("--pgrep-binary", default="pgrep")
    restore.add_argument(
        "--run-quiet-binary", default=str(Path.home() / ".claude/bin/run-quiet")
    )
    restore.set_defaults(function=command_restore)

    build = subparsers.add_parser(
        "build",
        help="build targets, queueing behind any current owner and reporting the outcome",
    )
    build.add_argument("targets", nargs="+", help="Lean modules to build, in order")
    build.add_argument("--profile", default="single")
    build.add_argument("--threads", type=positive_int, default=1)
    build.add_argument("--cores", default=None, help="taskset CPU list, e.g. 20-23")
    build.add_argument("--lean-root", type=Path, default=None)
    build.add_argument("--lock-file", type=Path, default=None)
    build.add_argument(
        "--run-dir", type=Path, default=None, help="durable run state; default is auto-named"
    )
    build.add_argument("--aggregate", nargs="+", default=None)
    build.add_argument("--serial-first", nargs="+", default=None)
    build.add_argument("--cache-mode", choices=("auto", "require", "off"), default=None)
    build.add_argument(
        "--run-arg",
        action="append",
        default=[],
        help=(
            "one argv token forwarded verbatim to `run`; a flag with a value needs two, as "
            "--run-arg=--cache-mode --run-arg=require. The ordinary front door needs none"
        ),
    )
    build.add_argument(
        "--lock-wait",
        type=nonnegative_int,
        default=3600,
        help="seconds to queue behind another build owner before refusing; holds nothing meanwhile",
    )
    build.add_argument(
        "--quiet-wait",
        type=nonnegative_int,
        default=120,
        help=(
            "seconds to wait for a foreign Lean process to go quiet, per target, while already "
            "holding the build lock; keep this small so a stalled wait cannot idle the lock"
        ),
    )
    build.add_argument(
        "--foreground",
        type=nonnegative_int,
        default=600,
        help="seconds to wait in the foreground before handing back a resume command",
    )
    build.add_argument("--error-lines", type=nonnegative_int, default=5)
    build.set_defaults(function=command_build)

    await_run = subparsers.add_parser(
        "await",
        help="block on one run and print a single completion envelope; never mutates it",
    )
    await_run.add_argument("run_dir", type=Path)
    await_run.add_argument("--timeout", type=positive_int, default=3600)
    await_run.add_argument("--error-lines", type=nonnegative_int, default=5)
    await_run.set_defaults(function=command_await)

    lock = subparsers.add_parser(
        "lock", help="name the current build owner; informational, never a reservation"
    )
    lock.add_argument("--lean-root", type=Path, default=LEAN_ROOT_DEFAULT)
    lock.add_argument("--lock-file", type=Path, default=None)
    lock.add_argument("--json", action="store_true")
    lock.set_defaults(function=command_lock)

    status = subparsers.add_parser("status", help="read a run's status without touching Lake")
    status.add_argument("run_dir", type=Path)
    status.add_argument("--json", action="store_true")
    status.set_defaults(function=command_status)
    return result


def main() -> None:
    args = parser().parse_args()
    try:
        absolutize_path_arguments(args)
        code = args.function(args)
    except Refused as error:
        print(f"lean-build-queue: {error}", file=sys.stderr)
        code = error.code
    raise SystemExit(code)


if __name__ == "__main__":
    main()
