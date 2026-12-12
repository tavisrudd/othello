"""Replay the C1451 finite subset-sum checks using exact integer arithmetic."""

import argparse
import hashlib
import json
import runpy
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from pathlib import Path

HERE = Path(__file__).resolve().parent
PACKET = HERE.parents[1] / "C1445" / "algorithmic-packet" / "verify.py"


def decision_tree(weights, multiplier):
    """Visit both decisions for every label and test the sum at every leaf."""
    total = sum(weights)
    hits = set()

    def visit(index, subtotal, mask):
        if index == len(weights):
            if multiplier * subtotal == total:
                hits.add(mask)
            return
        visit(index + 1, subtotal, mask)
        visit(index + 1, subtotal + weights[index], mask | (1 << index))

    visit(0, 0, 0)
    return hits


def by_combinations(weights, multiplier):
    """Independent oracle: recompute the sum from scratch for each index set."""
    total = sum(weights)
    hits = set()
    for size in range(len(weights) + 1):
        for indices in combinations(range(len(weights)), size):
            if multiplier * sum(weights[i] for i in indices) == total:
                hits.add(sum(1 << i for i in indices))
    return hits


def tag_mask(source, length):
    return sum(1 << (2 * i + ((source >> i) & 1)) for i in range(length))


def quarter_variants(xs, target):
    m = len(xs)
    A = sum(xs)
    small = list(range(A + 1, A + 2 * m))
    L = 1 + A + sum(small)
    tags = [L * 3**i + low for i, x in enumerate(xs, 1) for low in (0, x)]
    S = sum(tags)
    tagged_target = sum(tags[::2]) + target
    n = 4 * m
    B = 100 * n**2 * (S + 4 * tagged_target + n**2)
    residual = tags + small + [4 * tagged_target - S - sum(small)]
    even = [B + offset for offset in residual]

    n += 1
    B = 100 * n**2 * (S + 4 * tagged_target + n**2)
    q, r = divmod(B + S - 4 * tagged_target, 2 * m + 1)
    discounts = [q + l + (l > m - r) for l in range(-m, m + 1)]
    odd = [B + tag for tag in tags] + [B - d for d in discounts]
    assert len(set(discounts)) == len(discounts)
    assert sum(discounts) == B + S - 4 * tagged_target
    return even, odd


def balanced_expected(sources, m, pad_count):
    tags = {tag_mask(source, m) for source in sources}
    if pad_count == 0:
        return tags
    full = (1 << (2 * m + pad_count)) - 1
    chosen = {mask | ((1 << (2 * m)) if pad_count == 2 else 0)
              for mask in tags}
    return chosen | {full ^ mask for mask in chosen}


def sweep():
    packet = runpy.run_path(str(PACKET))
    tallies = {}
    domain = Counter()
    digest = hashlib.sha256()
    instances = [(xs, target)
                 for m in range(1, 4)
                 for xs in combinations_with_replacement(range(1, 5), m)
                 for target in range(sum(xs) + 1)]
    for xs, target in instances:
        m, A = len(xs), sum(xs)
        sources = {sum(1 << i for i in indices)
                   for size in range(m + 1)
                   for indices in combinations(range(m), size)
                   if sum(xs[i] for i in indices) == target}
        assert packet["subset_counts"](xs)[target] == len(sources)
        domain.update(["instances", f"m={m}"])
        for name, applies in (
            ("endpoint", target in (0, A)), ("repeat", len(set(xs)) < m),
            ("midpoint", 2 * target == A), ("no_solution", not sources),
        ):
            if applies:
                domain[name] += 1

        def check(name, weights, fraction, expected, size=None, bound=None,
                  distinct=True):
            n = len(weights)
            total = sum(weights)
            context = (name, xs, target, weights)
            assert min(weights) > 0 and total % fraction == 0, context
            if distinct:
                assert len(set(weights)) == n, context
            actual = decision_tree(weights, fraction)
            assert actual == by_combinations(weights, fraction), context
            assert actual == expected, (context, sorted(actual), sorted(expected))
            if size is not None:
                assert all(mask.bit_count() == size for mask in actual), context
            deviation = Fraction(max(abs(n * w - total) for w in weights), total)
            if bound is not None:
                assert deviation < Fraction(bound, n), (context, deviation)
            if name.startswith("packet_") and name != "packet_balanced_single":
                assert packet["subset_counts"](weights)[total // fraction] == len(actual), context
            row = tallies.setdefault(name, {"cases": 0, "subsets_per_oracle": 0,
                                            "hits": 0, "max_n_times_deviation": Fraction(0)})
            row["cases"] += 1
            row["subsets_per_oracle"] += 1 << n
            row["hits"] += len(actual)
            if "max_deviation_instance" not in row or n * deviation > row["max_n_times_deviation"]:
                row["max_n_times_deviation"] = n * deviation
                row["max_deviation_instance"] = [xs, target]
            digest.update((json.dumps([name, xs, target, weights, sorted(actual)],
                                      separators=(",", ":")) + "\n").encode())

        tagged_sources = {tag_mask(source, m) for source in sources}
        weights, threshold = packet["near_uniform_quarter"](xs, target)
        assert 4 * threshold == sum(weights)
        check("packet_quarter", weights, 4, tagged_sources, m, distinct=False)
        weights, threshold = packet["monodromy_instance"](xs, target)
        assert 4 * threshold == sum(weights)
        check("packet_monodromy", weights, 4, tagged_sources, m)
        even, odd = quarter_variants(xs, target)
        check("distinct_quarter_even", even, 4, tagged_sources, m, bound=1)
        check("distinct_quarter_odd", odd, 4, tagged_sources, m, bound=2)

        upper_sources = sources
        if 2 * target < A:
            upper_sources = {((1 << m) - 1) ^ source for source in sources}
        tags, tagged_target = packet["tagged"](xs, max(target, A - target))
        c = 2 * tagged_target - sum(tags)
        assert c >= 0
        check("packet_balanced_single", tags + ([c] if c else []), 2,
              balanced_expected(upper_sources, m, 1 if c else 0))
        weights, factor = packet["near_uniform_partition"](xs, target)
        assert factor == (2 if c else 1)
        check("packet_balanced_pair", weights, 2,
              balanced_expected(upper_sources, m, 2 if c else 0), len(weights) // 2)

        forced = A + 1
        augmented = (*xs, forced)
        shifted_target = target + forced
        tags, tagged_target = packet["tagged"](augmented, shifted_target)
        assert 2 * tagged_target - sum(tags) == 2 * target + 1 > 0
        weights, factor = packet["near_uniform_partition"](augmented, shifted_target)
        expected = balanced_expected({source | (1 << m) for source in sources}, m + 1, 2)
        assert factor == 2 and len(expected) == 2 * len(sources)
        check("forced_balanced_pair", weights, 2, expected, m + 2)

    for row in tallies.values():
        row["max_n_times_deviation"] = str(row["max_n_times_deviation"])
    return {
        "schema": 1,
        "domain": {"lengths": [1, 2, 3], "values": [1, 2, 3, 4],
                   "order": "nondecreasing", "targets": "0 through sum inclusive"},
        "coverage": dict(domain),
        "constructions": tallies,
        "rows_sha256": digest.hexdigest(),
        "packet_verify_sha256": hashlib.sha256(PACKET.read_bytes()).hexdigest(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("assertions must be enabled")
    output = json.dumps(sweep(), sort_keys=True, indent=2) + "\n"
    if args.check:
        if output.encode() != (HERE / "certificate.json").read_bytes():
            raise SystemExit("certificate differs from replay")
        print("certificate matches both exhaustive subset oracles")
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
