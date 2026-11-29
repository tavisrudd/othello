"""Regenerate or replay the fixed-six strategy in the full order-29 plane."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import struct
import subprocess
from tempfile import TemporaryDirectory

from geometry import FIXED, PENTAD, five_types, fixed_six_orbits, legal

HERE = Path(__file__).resolve().parent
RECORD = HERE / "fixed-six.json"
SEED = (*PENTAD, FIXED)


def generate(work, representatives, jobs):
    solver = work / "solver"
    subprocess.run(
        ["g++", "-std=c++17", "-O3", HERE / "strategy.cpp", "-o", solver], check=True
    )

    def solve(seventh):
        path = work / f"{seventh}.bin"
        result = subprocess.check_output(
            [solver, path, *map(str, (*SEED, seventh))], text=True
        )
        eighth, count = map(int, result.split())
        assert eighth >= 0 and count == len(legal((*SEED, seventh)))
        tenths = [v for (v,) in struct.iter_unpack("<H", path.read_bytes())]
        return dict(seventh=seventh, eighth=eighth, tenths=tenths)

    with ThreadPoolExecutor(jobs) as pool:
        rows = list(pool.map(solve, representatives))
    return dict(schema=1, q=29, finite_pentad=list(PENTAD), sixth=FIXED, rows=rows)


def replay(work, data, group, representatives, jobs):
    assert data["schema"] == 1 and data["q"] == 29
    assert data["finite_pentad"] == list(PENTAD) and data["sixth"] == FIXED
    assert [row["seventh"] for row in data["rows"]] == representatives
    branches = {}
    for row in data["rows"]:
        a, b = row["seventh"], row["eighth"]
        assert b in legal((*SEED, a))
        ninths = sorted(legal((*SEED, a, b)))
        choices = list(zip(ninths, row["tenths"], strict=True))
        for g in group:
            assert g[a] not in branches
            replies = sorted((g[c], g[d]) for c, d in choices)
            branches[g[a]] = (g[b], replies)
    assert set(branches) == legal(SEED)
    stream = work / "expanded"
    with stream.open("wb") as f:
        for a, (b, replies) in sorted(branches.items()):
            f.write(struct.pack("<HH", a, b))
            for c, d in replies:
                f.write(struct.pack("<HH", c, d))
    checker = work / "check"
    subprocess.run(
        ["rustc", "--edition=2021", "-O", HERE / "check.rs", "-o", checker], check=True
    )
    checked = subprocess.check_output([checker, stream, str(jobs)], text=True)
    sevens, tens, largest = map(int, checked.split())
    assert sevens == len(branches) and tens == sum(len(r) for _, r in branches.values())
    print(f"{sevens} legal sevenths, {tens} losing tens, largest residual {largest}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="generate, verify and save")
    mode.add_argument(
        "--rebuild", action="store_true", help="regenerate and compare to the record"
    )
    mode.add_argument(
        "--check", action="store_true", help="verify the recorded strategy directly"
    )
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    classes, regular = five_types()
    assert len(classes) == 10 and classes[regular] == 12
    group, representatives = fixed_six_orbits()
    print(
        f"{len(classes)} five-arc types, regular {regular}; {len(group)} symmetries, "
        f"{len(representatives)} seventh orbits"
    )
    with TemporaryDirectory() as temp:
        work = Path(temp)
        if args.check:
            data = json.loads(RECORD.read_text())
        else:
            data = generate(work, representatives, args.jobs)
        replay(work, data, group, representatives, args.jobs)
        # Keep each proof row together in the plain-text record.
        header = {k: v for k, v in data.items() if k != "rows"}
        content = json.dumps(header)[:-1] + ', "rows": [\n'
        content += ",\n".join(json.dumps(row) for row in data["rows"]) + "\n]}\n"
        if args.write:
            RECORD.write_text(content)
        elif args.rebuild:
            assert content == RECORD.read_text(), "regenerated strategy differs"


if __name__ == "__main__":
    main()
