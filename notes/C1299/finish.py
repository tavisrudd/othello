"""Winning finish sizes in the existing unrestricted opening strategies."""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
import lzma
from pathlib import Path
import struct
import subprocess
from tempfile import TemporaryDirectory

from orbits import legal

HERE = Path(__file__).resolve().parent


def leaves(q):
    if q == 29:
        card = HERE.parent / "C1298"
        raw = lzma.decompress((card / "strategy.json.xz").read_bytes())
        assert (
            sha256(raw).hexdigest()
            == json.loads((card / "result.json").read_bytes())["strategy_sha256"]
        )
        for target in json.loads(raw)["targets"]:
            six = tuple(target["finite_cells"])
            for a, b, last in target["rows"]:
                eight = (*six, a, b)
                yield eight, last
    else:
        card = HERE.parent / "C80"
        raw = lzma.decompress((card / "unrestricted-q31.proof.xz").read_bytes())
        data = json.loads((card / "unrestricted-q31.json").read_bytes())
        assert sha256(raw).hexdigest() == data["sha256"]
        pos = 0
        for target in data["targets"]:
            seven = tuple(target["cells"])
            for a, b, _, count in target["rows"]:
                end = pos + 2 * count
                yield (*seven, a, b), struct.unpack_from(f"<{count}H", raw, pos)
                pos = end
        assert pos == len(raw)


def measure(q, executable, deadline, jobs):
    def run(batch):
        seeds = []
        for base, last in batch:
            seeds.extend(
                (*base, p, r) for p, r in zip(sorted(legal(q, base)), last, strict=True)
            )
        data = "".join(" ".join(map(str, seed)) + "\n" for seed in seeds)
        result = subprocess.check_output([executable, str(q)], input=data, text=True)
        counts = Counter()
        late = []
        for seed, line in zip(seeds, result.splitlines(), strict=True):
            val, _, finish = line.split()
            assert val == "P"
            end = int(finish)
            counts[end] += 1
            if end > deadline:
                late.append(seed)
        return counts, late

    rows = list(leaves(q))
    batches = [rows[i : i + 32] for i in range(0, len(rows), 32)]
    histogram, exceptions = Counter(), []
    with ThreadPoolExecutor(jobs) as pool:
        for counts, late in pool.map(run, batches):
            histogram.update(counts)
            exceptions.extend(late)
    changes = [
        (seed, replacement(q, executable, deadline, seed)) for seed in exceptions
    ]
    return summarize(q, deadline, histogram, changes)


def summarize(q, deadline, histogram, changes):
    assert sum(n for end, n in histogram.items() if int(end) > deadline) == len(changes)
    return dict(
        q=q,
        original_finish_sizes={
            int(k): v
            for k, v in sorted(histogram.items(), key=lambda pair: int(pair[0]))
        },
        tested_deadline=deadline,
        guaranteed_by=deadline
        if all(r is not None for _, r in changes)
        else max(map(int, histogram)),
        corrections=[
            dict(old_finite_prefix=seed, new_last_cell=r) for seed, r in changes
        ],
    )


def replacement(q, executable, deadline, seed):
    # A successful move is certified against every response. Try only tails
    # within the verifier's 128-cell representation.
    parent = seed[:-1]
    for r in sorted(legal(q, parent)):
        if r == seed[-1] or len(legal(q, (*parent, r))) > 128:
            continue
        row = " ".join(map(str, (*parent, r))) + "\n"
        ok = subprocess.check_output(
            [executable, str(q), str(deadline)], input=row, text=True
        ).strip()
        if ok == "1":
            return r
    return None


def check_corrections(rows, executable):
    for row in rows:
        q, limit = row["q"], row["tested_deadline"]
        results = Counter()
        for change in row["corrections"]:
            old = change["old_finite_prefix"]
            new = [*old[:-1], change["new_last_cell"]]
            data = "".join(" ".join(map(str, s)) + "\n" for s in (old, new))
            reply = subprocess.check_output([executable, str(q)], input=data, text=True)
            (old_value, _, before), (new_value, _, after) = [
                line.split() for line in reply.splitlines()
            ]
            assert old_value == new_value == "P" and int(after) <= limit < int(before)
            results[(int(before), int(after))] += 1
        print(f"Order {q} corrected finish sizes (before, after): {dict(results)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--corrections-only", action="store_true")
    parser.add_argument("--jobs", type=int, default=8)
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    path = HERE / "finish.json"
    with TemporaryDirectory() as temp:
        binary = Path(temp) / "deadline"
        subprocess.run(
            [
                "rustc",
                "--edition=2021",
                "-O",
                "-Ctarget-cpu=native",
                HERE / "deadline.rs",
                "-o",
                binary,
            ],
            check=True,
        )
        if args.corrections_only:
            check_corrections(json.loads(path.read_bytes()), binary)
            return
        rows = [
            measure(q, binary, limit, args.jobs) for q, limit in ((29, 18), (31, 19))
        ]
        check_corrections(rows, binary)
    data = json.dumps(rows, indent=2) + "\n"
    if args.write:
        path.write_text(data)
    else:
        assert data == path.read_text()
    for row in rows:
        print(row["q"], row["original_finish_sizes"], row["guaranteed_by"])


if __name__ == "__main__":
    main()
