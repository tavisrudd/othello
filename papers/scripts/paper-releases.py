"""Preview stable paper releases. --apply publishes the highest existing vX.Y.Z tag.
Uses a fine-grained token from PAPER_RELEASES_TOKEN, then GH_TOKEN, then a
hidden prompt when authentication is required.
"""

import argparse
import collections
import json
import os
import re
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.error import HTTPError, URLError
from urllib.request import Request

from paper_repos import api_open, auth, git, guard, owner, root, select

CACHE_SECONDS = 24 * 60 * 60


def versions(tags):
    return {
        tuple(map(int, t[1:].split("."))): t
        for t in tags
        if re.fullmatch(r"v(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)", t)
    }


def cached_current(name):
    """A cache hit can skip work, never authorize publication."""
    directory = root / name / ".git"
    try:
        record = json.loads((directory / "paper-releases.json").read_text())
        if (
            record["repository"] != f"{owner}/{name}"
            or not 0 <= time.time() - record["checked"] < CACHE_SECONDS
        ):
            return None
        snapshot = (directory / "push-all-remote-tags").read_text().splitlines()
        local = git(
            name, "for-each-ref", "--format=%(objectname) %(refname)", "refs/tags"
        )
        if sorted(local.splitlines()) != sorted(snapshot):
            return None
        stable = versions(line.split(" refs/tags/", 1)[1] for line in snapshot)
        if not stable:
            return None
        tag = stable[max(stable)]
        if record["latest"] != tag or not isinstance(record["releases"][tag], int):
            return None
        if (
            git(name, "rev-parse", "--verify", f"refs/tags/{tag}^{{commit}}")
            == record["commit"]
        ):
            return tag
    except (OSError, ValueError, KeyError, TypeError, IndexError):
        pass
    return None


def remember(name, tag, sha, releases):
    directory = root / name / ".git"
    record = {
        "repository": f"{owner}/{name}",
        "checked": time.time(),
        "latest": tag,
        "commit": sha,
        "releases": releases,
    }
    try:
        with tempfile.NamedTemporaryFile(mode="w", dir=directory, delete=False) as tmp:
            json.dump(record, tmp, sort_keys=True)
        os.replace(tmp.name, directory / "paper-releases.json")
    except OSError as exc:
        print(f"{name}: release cache unavailable ({exc})", file=sys.stderr)


class RequestGate:
    """Space request starts across all workers and share GitHub cooldowns."""

    def __init__(self):
        self.lock = threading.Lock()
        self.cancel = threading.Event()
        self.next_start = 0.0

    def wait(self):
        while not self.cancel.is_set():
            with self.lock:
                now = time.monotonic()
                delay = self.next_start - now
                if delay <= 0:
                    self.next_start = now + 0.25
                    return
            self.cancel.wait(delay)
        raise SystemExit("Preview cancelled")

    def pause(self, seconds):
        with self.lock:
            self.next_start = max(self.next_start, time.monotonic() + seconds)


def cooldown(headers, attempt):
    retry = int(headers.get("Retry-After", "0"))
    if headers.get("X-RateLimit-Remaining") == "0":
        reset = int(headers.get("X-RateLimit-Reset", "0"))
        retry = max(retry, reset - int(time.time()) + 1)
    return retry if retry > 0 else 60 * 2**attempt


def api(path, body=None):
    req = Request("https://api.github.com/repos/" + owner + "/" + path, headers=headers)
    if body is not None:
        req.add_header("Content-Type", "application/json")
        req.data = json.dumps(body).encode()
    for attempt in range(4):
        gate.wait()
        try:
            with api_open(req, timeout=30) as r:
                if r.headers.get("X-RateLimit-Remaining") == "0":
                    delay = cooldown(r.headers, attempt)
                    gate.pause(delay)
                    print(
                        f"GitHub quota exhausted. Next request in {delay}s.",
                        file=sys.stderr,
                    )
                return json.load(r)
        except HTTPError as e:
            message = e.read(500).decode(errors="replace")
            limited = e.code == 429 or (
                e.code == 403
                and (
                    "Retry-After" in e.headers
                    or e.headers.get("X-RateLimit-Remaining") == "0"
                    or "rate limit" in message.lower()
                )
            )
            if limited:
                delay = cooldown(e.headers, attempt)
                gate.pause(delay)
                if body is None and attempt < 3:
                    print(
                        f"GitHub rate limit. Pausing all reads for {delay}s.",
                        file=sys.stderr,
                    )
                    continue
                raise SystemExit(
                    f"{path}: rate limited. Wait {delay}s and preview again."
                ) from None
            raise SystemExit(f"{path}: {e} {message}") from None
        except (TimeoutError, URLError) as e:
            raise SystemExit(f"{path}: {e}. Preview again before retrying.") from None


def preview(names, jobs):
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        futures = {pool.submit(plan, name): name for name in names}
        try:
            for future in as_completed(futures):
                yield futures[future], future.result()
        except BaseException:
            gate.cancel.set()
            for future in futures:
                future.cancel()
            raise


def pages(path):
    page = 1
    while True:
        rows = api(f"{path}?per_page=100&page={page}")
        yield from rows
        if len(rows) < 100:
            return
        page += 1


def plan(name):
    repo = api(name)
    if (
        repo["full_name"] != f"{owner}/{name}"
        or repo["visibility"] != "public"
        or repo["archived"]
        or repo["disabled"]
        or repo["fork"]
    ):
        return "skip", "ineligible repository"
    local = versions(git(name, "tag", "--list").splitlines())
    tags = {r["name"]: r["commit"]["sha"] for r in pages(name + "/tags")}
    remote = versions(tags)
    if not local or not remote:
        return "skip", "no stable tag locally or on GitHub"
    tag = remote[max(remote)]
    here = local[max(local)]
    if tag != here:
        return "skip", f"local {here}, GitHub {tag}"
    sha = git(name, "rev-parse", "--verify", f"refs/tags/{tag}^{{commit}}")
    if sha != tags[tag]:
        return "skip", f"{tag} commit differs"
    releases = list(pages(name + "/releases"))
    published = [r for r in releases if not r["draft"] and not r["prerelease"]]
    if published:
        last = api(name + "/releases/latest")["tag_name"]
        if last == tag:
            remember(name, tag, sha, {r["tag_name"]: r["id"] for r in published})
            return "current", tag
        if not versions([last]) or max(versions([last])) >= max(remote):
            return "skip", f"review latest release {last} vs tag {tag}"
        if any(v > max(remote) for v in versions(r["tag_name"] for r in published)):
            return "skip", "newer release already exists"
    else:
        last = "(none)"
    if any(r["tag_name"] == tag for r in releases):
        return "skip", f"release, draft or prerelease already exists for {tag}"
    return "ready", (last, tag, sha, repo["id"])


def run():
    global headers, gate
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--apply", action="store_true", help="publish matching releases on GitHub"
    )
    parser.add_argument(
        "--refresh",
        action="store_true",
        help="ignore the 24-hour cache and query GitHub for every selected repository",
    )
    parser.add_argument(
        "--jobs",
        type=int,
        choices=range(1, 5),
        default=3,
        help="concurrent preview workers (default: 3, max 4). Publishing stays serial",
    )
    parser.add_argument(
        "repos", nargs="*", help="active local paper repos (default: all)"
    )
    args = parser.parse_args()
    names = select(args.repos)
    counts = collections.Counter()
    unchecked = []
    for name in names:
        tag = None if args.refresh else cached_current(name)
        if tag:
            print("cached", name, tag, flush=True)
            counts["cached"] += 1
        else:
            unchecked.append(name)
    if not unchecked:
        print(dict(counts))
        return
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "paper-releases"}
    headers.update(auth("releases", required=args.apply or len(unchecked) > 5))
    pending = {}
    gate = RequestGate()
    for name, (status, detail) in preview(unchecked, args.jobs):
        counts[status] += 1
        if status == "ready":
            pending[name] = detail
            detail = f"{detail[0]} -> {detail[1]} ({detail[2][:10]})"
        print(status, name, detail, flush=True)
    print(dict(counts), flush=True)
    if args.apply:
        for name, expected in sorted(pending.items()):
            guard(name)
            if plan(name) != ("ready", expected):
                raise SystemExit(f"{name}: changed during preview. Rerun.")
            _, tag, sha, _ = expected
            result = api(
                name + "/releases",
                {
                    "tag_name": tag,
                    "name": tag,
                    "body": tag,
                    "target_commitish": sha,
                    "draft": False,
                    "prerelease": False,
                    "generate_release_notes": False,
                    "make_latest": "true",
                },
            )
            print("published", result["html_url"], flush=True)
            if result["tag_name"] != tag or result["body"] != tag:
                raise SystemExit(f"{name}: check published content")
            remember(name, tag, sha, {tag: result["id"]})
            time.sleep(2)
    if counts["skip"]:
        raise SystemExit(1)


if __name__ == "__main__":
    run()
