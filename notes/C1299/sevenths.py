"""Regenerate or verify the seventh-move profile of the marked six at order 31."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from hashlib import sha256
import json
import lzma
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory

from orbits import all_orbits, legal

HERE = Path(__file__).resolve().parent
SHARED = HERE.parent / "C80"
PROOF = HERE / "sevenths-q31.proof.xz"
RESULT = HERE / "sevenths-q31.json"
FIELDS = (11, 19, 29, 31, 41, 59, 61)
HEADER = struct.Struct("<HHHH")


def write_row(solver, folder, seed, branch):
    a, b = branch
    prefix = folder / f"{a}-{b}"
    x, y = divmod(b, 31)
    output = subprocess.check_output(
        [
            solver,
            "--mixed-strategy",
            str(x),
            str(y),
            str(prefix) + ".bin",
            *map(str, (*seed, a)),
        ],
        text=True,
    )
    c, legal_after_b = map(int, output.split())
    if c < 0:
        raise ValueError(f"found a losing eighth position at {a}, {b}")
    return c, legal_after_b, Path(str(prefix) + ".bin").read_bytes()


def make_proof(folder, jobs, seed, branches):
    binary = folder / "search"
    subprocess.run(
        ["g++", "-std=c++20", "-O3", SHARED / "pentad_deletion.cpp", "-o", binary],
        check=True,
    )
    with ThreadPoolExecutor(jobs) as pool:
        rows = pool.map(partial(write_row, binary, folder, seed), branches)
        return pack(branches, rows)


def pack(branches, rows):
    stream = bytearray()
    for (a, b), (c, n, buf) in zip(branches, rows, strict=True):
        assert c >= 0 and len(buf) % 2 == 0
        stream.extend(HEADER.pack(a, b, c, n))
        stream.extend(struct.pack("<H", len(buf) // 2))
        stream.extend(buf)
    return bytes(stream)


def board_menus(checker, seed, orbits):
    menus = {}
    for group in orbits:
        a = group[0]
        args = [str(p) for p in (*seed, a)]
        reply = subprocess.check_output([checker, "--mixed-menu", *args], text=True)
        actual = list(map(int, reply.split()))
        menu = sorted(legal(31, (*seed, a)))
        assert set(actual) == set(menu) and len(actual) == len(menu)
        menus[a] = menu
    return menus


def verify(folder, checker, seed, menus, groups, raw, jobs):
    summaries = []
    batches = []
    offset = 0
    for group in groups:
        a = group[0]
        lines = []
        boundary = 0
        for b in menus[a]:
            ra, rb, c, n = HEADER.unpack_from(raw, offset)
            assert (ra, rb) == (a, b)
            offset += HEADER.size
            (size,) = struct.unpack_from("<H", raw, offset)
            offset += 2
            end = offset + 2 * size
            assert end <= len(raw)
            part = folder / f"{a}-{b}.moves"
            part.write_bytes(raw[offset:end])
            offset = end
            lines.append(f"{b} {c} {n} {part}\n")
            boundary += size
        for i in range(0, len(lines), 40):
            path = folder / f"{a}-{i}.batch"
            path.write_text("".join(lines[i : i + 40]))
            batches.append([checker, "--compact-batch", *map(str, (*seed, a)), path])
        summaries.append(
            dict(
                seventh=divmod(a, 31),
                orbit=len(group),
                eighths=len(lines),
                checked_elevens=boundary,
            )
        )
    assert offset == len(raw)
    with ThreadPoolExecutor(jobs) as pool:
        list(pool.map(lambda cmd: subprocess.run(cmd, check=True), batches))
    return dict(
        q=31,
        finite_six=seed,
        raw_sha256=sha256(raw).hexdigest(),
        winning_sevenths=sum(map(len, groups)),
        orbits=summaries,
    )


def check_geometry():
    expected = []
    for q in FIELDS:
        _, groups = all_orbits(q)
        special = [12] * (q % 5 == 1) + [20] * (q % 3 == 1)
        total = (q - 5) * (q - 9)
        assert sorted(map(len, groups)) == sorted(
            special + [60] * ((total - sum(special)) // 60)
        )
        expected.extend([q, g[0], *g] for g in groups)
    assert [list(map(int, line.split())) for line in sys.stdin] == expected
    print("Independent frame enumeration agrees at seven field orders.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    for flag in ("--write", "--rebuild", "--check", "--check-geometry"):
        mode.add_argument(flag, action="store_true")
    parser.add_argument(
        "--rational",
        action="store_true",
        help="verify the separate common rational arc",
    )
    parser.add_argument("--jobs", type=int, default=8)
    args = parser.parse_args()
    if args.check_geometry:
        check_geometry()
        return
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    proof_path, result_path = PROOF, RESULT
    if args.rational:
        from rational import cells

        *seed, a = cells(31)
        groups = [[a]]
        proof_path = HERE / "rational-q31.proof.xz"
        result_path = HERE / "rational-q31.json"
    else:
        seed, groups = all_orbits(31)
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        checker = folder / "check"
        subprocess.run(
            [
                "rustc",
                "--edition=2021",
                "-O",
                "-Ctarget-cpu=native",
                SHARED / "pentad_proof_check.rs",
                "-o",
                checker,
            ],
            check=True,
        )
        menus = board_menus(checker, seed, groups)
        branches = [(a, b) for a, menu in menus.items() for b in menu]
        raw = (
            lzma.decompress(proof_path.read_bytes())
            if args.check
            else make_proof(folder, args.jobs, seed, branches)
        )
        result = verify(folder, checker, seed, menus, groups, raw, args.jobs)
        if args.rational:
            from rational import incidence_control

            result["labeled_secants"] = incidence_control()
            result["scope"] = "one specified seventh"
        content = json.dumps(result, indent=2) + "\n"
        if args.write:
            proof_path.write_bytes(lzma.compress(raw))
            result_path.write_text(content)
        else:
            assert result_path.read_text() == content
            if args.rebuild:
                assert raw == lzma.decompress(proof_path.read_bytes())
        print(
            f"{len(branches)} eighths, {sum(x['checked_elevens'] for x in result['orbits'])} "
            f"losing eleven-point positions, {result['winning_sevenths']} winning sevenths."
        )


if __name__ == "__main__":
    main()
