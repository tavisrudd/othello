"""Check both bounds for each order-29 seventh and the lower bound after eight at 31."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from functools import partial
import json
import lzma
from pathlib import Path
import struct
import subprocess

from classify import line, replay
from pairs import HERE, all_orbits, partition
from repair import moves


def control_29(checker, search):
    q = 29
    seed, groups = all_orbits(q)
    previous = HERE.parent / "C1300"
    original = json.loads((HERE.parent / "C1297/fixed-six.json").read_text())
    assert (*original["finite_pentad"], original["sixth"]) == seed
    raw = lzma.decompress((previous / "fixed-29.proof.xz").read_bytes())
    lower = []
    upper = []
    offset = 0
    for group, row in zip(groups, original["rows"], strict=True):
        a = group[0]
        assert a == row["seventh"]
        prefix = (*seed, a)
        if search:
            assert moves(search, "value", q, 14, prefix) == [0]
        size = len(row["tenths"])
        choices = struct.unpack_from(f"<{size}H", raw, offset)
        offset += 2 * size
        lower.append(line(prefix))
        upper.append(line((*prefix, row["eighth"]), choices))
    assert offset == len(raw)
    for bound, lines in ((14, lower), (16, upper)):
        subprocess.run(
            [checker, str(q), str(bound)],
            input="\n".join(lines) + "\n",
            text=True,
            check=True,
        )
    return sum(map(len, groups))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("replay", type=Path)
    p.add_argument(
        "--search", type=Path, help="also recompute the lower values with C++"
    )
    p.add_argument("--jobs", type=int, default=8)
    args = p.parse_args()
    if args.jobs < 1:
        p.error("--jobs must be positive")
    count = control_29(args.replay, args.search)
    print(f"All {count} order-29 sevenths have optimal duration 16.", flush=True)
    seed, _, _, _, pairs = partition()
    prefixes = [(*seed, a, b) for a, b in pairs]
    if args.search:
        with ThreadPoolExecutor(args.jobs) as pool:
            for value in pool.map(
                partial(moves, args.search, "value", 31, 15), prefixes
            ):
                assert value == [0]
    replay(args.replay, args.jobs, 15, [line(p) for p in prefixes])
    print(f"All {len(pairs)} order-31 pair orbits deny a win by 15.")


if __name__ == "__main__":
    main()
