"""Generate and independently replay the empty-board strategy at order 29."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
import lzma
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory

from openings import (
    Q,
    cell,
    golden_responses,
    deletions,
    five_classes,
    frame_responses,
    legal,
    seventh_orbits,
)


HERE = Path(__file__).resolve().parent
SHARED = HERE.parent / "C1297"
PROOF = HERE / "strategy.json.xz"
RESULT = HERE / "result.json"
SEEDS = [(0, 30, 310, 82), (0, 30, 646, 142)]


def generate(work, jobs):
    solver = work / "solver"
    subprocess.run(
        ["g++", "-std=c++17", "-O3", SHARED / "strategy.cpp", "-o", solver], check=True
    )

    def one(task):
        seed, a = task
        dest = work / ("-".join(map(str, (*seed, a))) + ".bin")
        output = subprocess.check_output(
            [solver, dest, *map(str, (*seed, a))], text=True
        )
        b, _ = map(int, output.split())
        if b < 0:
            raise ValueError(f"no winning eighth for {seed}, {a}")
        return [a, b, [p for (p,) in struct.iter_unpack("<H", dest.read_bytes())]]

    targets = []
    with ThreadPoolExecutor(jobs) as pool:
        for seed in SEEDS:
            rows = list(pool.map(one, [(seed, a) for a in seventh_orbits(seed)]))
            targets.append(dict(finite_cells=list(seed), rows=rows))
    return dict(schema=1, q=Q, targets=targets)


def replay_six(work, checker, target, jobs):
    seed = tuple(target["finite_cells"])
    transport = seventh_orbits(seed)
    assert [a for a, b, tenths in target["rows"]] == list(transport)
    expanded = {}
    for a, b, tenths in target["rows"]:
        assert b in legal((*seed, a))
        ninths = sorted(legal((*seed, a, b)))
        choices = list(zip(ninths, tenths, strict=True))
        for seventh, g in transport[a].items():
            assert seventh not in expanded
            expanded[seventh] = (g[b], sorted((g[c], g[d]) for c, d in choices))
    assert set(expanded) == legal(seed)
    stream = work / "expanded"
    with stream.open("wb") as out:
        for a, (b, choices) in sorted(expanded.items()):
            out.write(struct.pack("<HH", a, b))
            for c, d in choices:
                out.write(struct.pack("<HH", c, d))
    actual = subprocess.check_output(
        [checker, stream, str(jobs), *map(str, seed)], text=True
    )
    sevens, tens, largest = map(int, actual.split())
    assert sevens == len(expanded) and tens == sum(len(v[1]) for v in expanded.values())
    print(f"{seed}: {sevens} sevenths, {tens} checked tenths", flush=True)
    return dict(
        finite_cells=seed,
        seventh_orbits=len(transport),
        legal_sevenths=sevens,
        stored_tenths=sum(len(row[2]) for row in target["rows"]),
        checked_tenths=tens,
        largest_residual=largest,
    )


def opening_result(targets):
    table = five_classes()
    witnesses = defaultdict(dict)
    labels = []
    for i, row in enumerate(targets):
        seed = tuple(row["finite_cells"])
        types = deletions(seed, table)
        labels.append(set(types))
        for a, b in frame_responses(seed):
            assert b not in witnesses[a], "overlapping projective classes of sixes"
            witnesses[a][b] = i
    assert set(witnesses) == set(table) == legal((0, Q + 1))
    classes = []
    for typ, size in sorted(Counter(table.values()).items()):
        p = cell(typ)
        counts = {len(witnesses[a]) for a in table if table[a] == typ}
        (count,) = counts
        indices = [i for i, group in enumerate(labels) if typ in group]
        for a in table:
            if table[a] != typ:
                continue
            assert set(witnesses[a].values()) == set(indices)
            assert set(witnesses[a]) <= legal((0, Q + 1, a))
        classes.append(
            dict(
                homogeneous_fifth=typ,
                affine_index=p,
                frame_fifths=size,
                targets=indices,
                certified_sixths_per_fifth=count,
                canonical_winning_sixths=sorted(witnesses[p]),
            )
        )
    golden = golden_responses(witnesses)
    return dict(
        golden_pentad_new_sixths=[divmod(r, Q) for r in golden],
        legal_fifths=len(table),
        five_types=classes,
        fifth_sixth_pairs=sum(map(len, witnesses.values())),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--write", action="store_true", help="generate and save after full replay"
    )
    mode.add_argument(
        "--rebuild", action="store_true", help="regenerate the strategy and compare"
    )
    mode.add_argument(
        "--check", action="store_true", help="replay the tracked strategy"
    )
    mode.add_argument(
        "--check-frame",
        action="store_true",
        help="compare frame witnesses to GAP triples on stdin",
    )
    parser.add_argument("--jobs", type=int, default=8)
    args = parser.parse_args()
    if args.check_frame:
        expected = sorted(
            (a, b, i) for i, s in enumerate(SEEDS) for a, b in frame_responses(s)
        )
        actual = [tuple(map(int, line.split())) for line in sys.stdin]
        assert actual == expected and {a for a, b, i in expected} == legal((0, Q + 1))
        print(f"{len(actual)} frame response pairs independently verified")
        return
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    with TemporaryDirectory() as directory:
        work = Path(directory)
        raw = lzma.decompress(PROOF.read_bytes()) if args.check else None
        if raw is None:
            proof = generate(work, args.jobs)
            raw = json.dumps(proof, separators=(",", ":")).encode()
        else:
            proof = json.loads(raw)
        assert proof["schema"] == 1 and proof["q"] == Q
        assert [tuple(t["finite_cells"]) for t in proof["targets"]] == SEEDS
        if args.rebuild:
            assert raw == lzma.decompress(PROOF.read_bytes()), "strategy differs"
        checker = work / "check"
        subprocess.run(
            ["rustc", "--edition=2021", "-O", SHARED / "check.rs", "-o", checker],
            check=True,
        )
        rows = [replay_six(work, checker, t, args.jobs) for t in proof["targets"]]
        result = dict(
            q=Q,
            strategy_sha256=sha256(raw).hexdigest(),
            targets=rows,
            **opening_result(rows),
        )
        content = json.dumps(result, indent=2) + "\n"
        if args.write:
            PROOF.write_bytes(lzma.compress(raw, preset=6))
            RESULT.write_text(content)
        else:
            assert RESULT.read_text() == content, "replay differs from recorded result"
        print(
            f"All {result['legal_fifths']} fifth moves give the second player a winning sixth. "
            f"{result['fifth_sixth_pairs']} certified pairs. Empty position P."
        )


if __name__ == "__main__":
    main()
