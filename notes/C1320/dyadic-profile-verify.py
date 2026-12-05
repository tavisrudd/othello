#!/usr/bin/env python3
"""Independent exact dyadic product-minor and optimal-profile checker.

Uses the accepted Fraction local-factor checker, not the search generator.
No sockets or daemons. --native additionally checks projected binary blocks.
Frames are pairs of column vectors. Profile masks refer to the union over
all score-optimal, lexicographically minimal-demand free four-subsets.
"""
import argparse
from collections import Counter
from fractions import Fraction
import importlib.util
from itertools import combinations
import json
import lzma
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("accepted_word_checker", HERE / "crowded-ten-verify.py")
accepted = importlib.util.module_from_spec(spec)
spec.loader.exec_module(accepted)
require = accepted.require


def common_length(a, b):
    return next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))


def frame_distance(left, right):
    determinant = accepted.determinant(*left)
    a, c = left[0]
    b, d = left[1]
    entries = [Fraction(d * x - b * y, determinant) for x, y in right]
    entries += [Fraction(-c * x + a * y, determinant) for x, y in right]
    minimum = min(accepted.valuation(x, 2) for x in entries if x)
    relative_det = Fraction(accepted.determinant(*right), determinant)
    return accepted.valuation(relative_det, 2) - 2 * minimum


def profile_check(case, frames):
    if "vertices" not in case:
        require(not any(key in case for key in ("free", "profile", "profile_mask")), "profile needs vertices")
        return 0
    vertices = case["vertices"]
    require(len(vertices) == 10 and all(isinstance(v, str) and
            (not v or v[0] in "012" and all(c in "01" for c in v[1:])) for v in vertices), "bad vertex paths")
    distances = [[len(a) + len(b) - 2 * common_length(a, b) for b in vertices] for a in vertices]
    for i, j in combinations(range(10), 2):
        require(frame_distance(frames[i], frames[j]) == distances[i][j], "frame/path distance mismatch")
    unique = sorted(set(vertices))
    labels = {(1, (3, 1, 1)): 1, (1, (2, 2, 1)): 2, (2, (3, 1)): 4,
              (2, (2, 2)): 8, (3, (3,)): 16}
    records = []
    for free in combinations(range(10), 4):
        free_set = set(free)
        pins = [i for i in range(10) if i not in free_set]
        score = sum(distances[i][j] for group in (free, pins) for i, j in combinations(group, 2))
        demands = []
        root_profile = None
        any_profile = 0
        for vertex in unique:
            residents = sum(vertices[i] == vertex for i in pins)
            if not residents:
                continue
            arm_pins = Counter()
            for i in pins:
                other = vertices[i]
                if other != vertex:
                    direction = other[len(vertex)] if other.startswith(vertex) else "parent"
                    arm_pins[direction] += 1
            demands.append(residents + len(arm_pins))
            flag = labels.get((residents, tuple(sorted(arm_pins.values(), reverse=True))), 0)
            any_profile |= flag
            if vertex == "":
                root_profile = flag
        lex = tuple(demands.count(d) for d in (6, 5, 4))
        records.append((score, lex, free, root_profile, any_profile))
    best_score = max(row[0] for row in records)
    best_lex = min(row[1] for row in records if row[0] == best_score)
    optimal = [row for row in records if row[:2] == (best_score, best_lex)]
    actual = anywhere = 0
    for row in optimal:
        anywhere |= row[4]
        if row[3] is not None:
            actual |= row[3]
    if "free" in case:
        selected = tuple(sorted(case["free"]))
        require(len(selected) == len(set(selected)) == 4, "bad selected free set")
        require(any(row[2] == selected for row in optimal), "selected free set not score/lex optimal")
    claimed = case["profile_mask"]
    require(type(claimed) is int and 0 <= claimed < 32, "bad profile mask")
    require(claimed == actual, "optimal root profile mask mismatch")
    require(case["any_mask"] == anywhere, "any-hub profile mask mismatch")
    return actual


def check_case(case, native):
    require(case.get("p", case.get("prime")) == 2, "only dyadic inputs supported")
    raw_frames = case["frames"]
    require(len(raw_frames) == 10, "need ten slot frames")
    frames = []
    for frame in raw_frames:
        require(len(frame) == 2 and all(len(vector) == 2 and all(type(x) is int for x in vector)
                                      for vector in frame), "bad integer frame")
        frame = tuple(tuple(vector) for vector in frame)
        require(accepted.determinant(*frame) != 0, "singular frame")
        frames.append(frame)
    frames = tuple(frames)
    factors = [[accepted.factor_values(tuple(factor), frames, 2) for factor in product]
               for product in case["witness"]]
    factors += [accepted.supplemental_factors(extra, frames, 2) for extra in case.get("extra", [])]
    pivots = case["pivots"] + case.get("extra_pivots", [])
    require(len(factors) == len(pivots) == len(set(pivots)) == 42, "need 42 columns and unique pivots")
    require(all(type(word) is int and 0 <= word < 1024 for word in pivots), "bad pivot word")
    columns = []
    for product in factors:
        require(sorted(slot for support, _ in product for slot in support) == list(range(10)), "factors must partition slots")
        column = []
        for word in pivots:
            value = 1
            for support, local in product:
                local_word = sum(((word >> slot) & 1) << j for j, slot in enumerate(support))
                value = value * local[local_word] % 2
            column.append(value)
        columns.append(column)
    require(accepted.modular_rank(columns, 2) == 42, "product minor is singular")
    if native is not None:
        accepted.native_binary_blocks(columns, native)
    return profile_check(case, frames)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("witness", type=Path)
    parser.add_argument("--native", action="store_true")
    parser.add_argument("--ergodis", type=Path, default=Path("/home/tavis/.cache/ergodis/target/ergodis-private/debug/ergodis"))
    args = parser.parse_args()
    with lzma.open(args.witness, "rt", encoding="utf-8") as stream:
        witness = json.load(stream)
    histogram = Counter()
    for index, case in enumerate(witness["cases"]):
        try:
            mask = check_case(case, args.ergodis if args.native else None)
        except (ValueError, KeyError, TypeError) as error:
            raise ValueError(f"case {case.get('id', index)}: {error}") from error
        histogram["".join(name for bit, name in enumerate("ABCDE") if mask & (1 << bit)) or "none"] += 1
    require(witness["cases"], "empty witness")
    print(json.dumps({"case_count": len(witness["cases"]), "rank": 42,
                      "native_case_count": len(witness["cases"]) if args.native else 0,
                      "optimal_root_profile_histogram": dict(sorted(histogram.items()))}, sort_keys=True))


if __name__ == "__main__":
    main()
