"""Independently replay upper and lower cap deadlines from the recorded strategies."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import lzma
from pathlib import Path
import struct
import subprocess

from openings import HERE, finite_seed, frames, legal, orbits, roots
from upper import leaves


def upper_opening(q):
    if q == 29:
        original = json.loads(
            lzma.decompress((HERE.parent / "C1298/strategy.json.xz").read_bytes())
        )
        required = legal(q, (0, q + 1))
        fifth = None
    else:
        original = json.loads((HERE.parent / "C80/unrestricted-q31.json").read_bytes())
        _, pentad, _ = finite_seed(q)
        _, (fifth,) = next(frames(q, pentad))
        required = legal(q, (0, q + 1, fifth))
    covered = set()
    for target in original["targets"]:
        key = "finite_cells" if q == 29 else "cells"
        seed = tuple(target[key])
        assert list(orbits(q, seed)) == [r[0] for r in target["rows"]]
        for _, rest in frames(q, seed):
            if fifth is None:
                covered.update(rest)
            elif fifth in rest:
                covered.update(p for p in rest if p != fifth)
    assert covered == required
    print(q, "covered opening moves", len(covered), flush=True)


def upper_rows(q):
    upper_opening(q)
    raw = lzma.decompress((HERE / f"upper-{q}.proof.xz").read_bytes())
    detail = json.loads((HERE / f"upper-{q}.json").read_bytes())
    repair_raw = lzma.decompress((HERE / f"repairs-{q}.proof.xz").read_bytes())
    repairs = json.loads((HERE / f"repairs-{q}.json").read_bytes())["repairs"]
    patched = {}
    off = 0
    for i, cell, n in repairs:
        assert cell >= 0 and i not in patched
        patched[i] = (cell, struct.unpack_from(f"<{n}h", repair_raw, off))
        off += 2 * n
    assert off == len(repair_raw)
    off = 0
    holes = []
    changed = 0
    count = 0
    for i, (seed, old) in enumerate(leaves(q)):
        n = len(old)
        choices = struct.unpack_from(f"<{n}h", raw, off)
        off += 2 * n
        changed += sum(a != b for a, b in zip(old, choices, strict=True))
        bad = [[i, j] for j, a in enumerate(choices) if a < 0]
        holes.extend(bad)
        if bad:
            cell, choices = patched.pop(i)
            assert cell in legal(q, seed[:-1])
            seed = (*seed[:-1], cell)
        assert all(c >= 0 for c in choices)
        count += len(choices)
        yield " ".join(map(str, seed)) + " | " + " ".join(map(str, choices))
    assert off == len(raw) and not patched
    assert detail["choices"] == len(raw) // 2 and detail["rows"] == i + 1
    assert holes == detail["exceptions"] and changed == detail["changed"]
    print(q, "covered final responses", count, flush=True)


def lower_rows(q):
    data = json.loads((HERE / f"lower-{q}.json").read_bytes())
    seeds = [tuple(t["seed"]) for t in data["roots"]]
    groups = roots(q, seeds)
    for target, (seed, group) in zip(data["roots"], groups, strict=True):
        assert tuple(target["seed"]) == seed
        assert [(p, w) for p, w, _ in target["rows"]] == list(group.items())
        for p, w, r in target["rows"]:
            assert r == min(legal(q, (*seed, p)))
            yield " ".join(map(str, (*seed, p, r)))


def obstruction_rows(q):
    detail = json.loads((HERE / f"upper-{q}.json").read_bytes())
    by_row = {}
    for i, j in detail["exceptions"]:
        by_row.setdefault(i, []).append(j)
    for i, (seed, old) in enumerate(leaves(q)):
        if i in by_row:
            menu = sorted(legal(q, seed))
            assert len(menu) == len(old)
            for j in by_row.pop(i):
                yield " ".join(map(str, (*seed, menu[j])))
    assert not by_row


def batches(rows, size):
    batch = []
    for row in rows:
        batch.append(row)
        if len(batch) == size:
            yield "\n".join(batch) + "\n"
            batch = []
    if batch:
        yield "\n".join(batch) + "\n"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("order", type=int, choices=(29, 31))
    p.add_argument("direction", choices=("upper", "lower", "obstructions"))
    p.add_argument("binary", type=Path)
    p.add_argument("--jobs", type=int, default=8)
    args = p.parse_args()
    q = args.order
    upper = args.direction == "upper"
    limit = (16 if q == 29 else 17) - (2 if args.direction == "lower" else 0)
    rows = {"upper": upper_rows, "lower": lower_rows, "obstructions": obstruction_rows}[
        args.direction
    ](q)

    def run(data):
        subprocess.run(
            [args.binary, str(q), str(limit)], input=data, text=True, check=True
        )

    with ThreadPoolExecutor(args.jobs) as pool:
        list(pool.map(run, batches(rows, 8 if upper else 2), buffersize=2 * args.jobs))
    print(q, args.direction, limit, "verified", flush=True)


if __name__ == "__main__":
    main()
