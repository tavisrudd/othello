"""Exact C1453 clustering checks. Run with ordinary (non-optimized) Python."""
import argparse
from bisect import bisect_left
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import accumulate, combinations_with_replacement, product
from math import lcm, prod
from pathlib import Path
import json


TOLERANCES = (Fraction(1, 8), Fraction(1), Fraction(2))
ALPHABET = (1, 2, 3, 4)


def grid(n, eta):
    base = 1 + min(eta, 1) / (2 * n)
    powers = [Fraction(1)]
    while powers[-1] < n + 1:
        powers.append(powers[-1] * base)
    exponents = [0] + [bisect_left(powers, h + 1) for h in range(1, n + 1)]
    assert all(powers[k - 1] < h + 1 <= powers[k]
               for h, k in enumerate(exponents) if h)
    assert base**n <= 1 + eta
    return exponents


def interval_dp(weights, exponents):
    sums = list(accumulate(weights, initial=0))
    squares = list(accumulate((w*w for w in weights), initial=0))
    states = [{0: (Fraction(0), ())}]
    for end in range(1, len(weights) + 1):
        frontier = {}
        for start in range(end):
            length = end - start
            error = squares[end] - squares[start] - Fraction(
                (sums[end] - sums[start])**2, length)
            for cost, (previous, cuts) in states[start].items():
                rounded = cost + exponents[length]
                candidate = previous + error, (*cuts, end)
                if rounded not in frontier or candidate < frontier[rounded]:
                    frontier[rounded] = candidate
        states.append(frontier)
    return sorted(states[-1].items())


def merge(blocks):
    counts = Counter()
    for mean, size in blocks:
        counts[mean] += size
    return tuple(sorted(counts.items()))


def direct_width(blocks):
    total = sum(mean * size for mean, size in blocks)
    factors = [range(size + 1) for _, size in blocks]
    q0 = sum(2 * sum(k * mean for k, (mean, _) in zip(counts, blocks)) == total
             for counts in product(*factors))
    dimension = prod(map(len, factors))
    assert (dimension - q0) % 2 == 0
    phasor = (dimension - q0) // 2
    return dimension, q0, phasor, phasor - 1


@cache
def labelled_partitions(n):
    """Restricted growth: put the next label in any old block or a new one."""
    if not n:
        return ((),)
    result = []
    for partition in labelled_partitions(n - 1):
        for index in range(len(partition)):
            block = (*partition[index], n - 1)
            result.append((*partition[:index], block, *partition[index + 1:]))
        result.append((*partition, (n - 1,)))
    return tuple(result)


def oracle_width(blocks):
    """Coefficient of half the total in a product of finite geometric sums."""
    denominator = lcm(*(mean.denominator for mean, _ in blocks))
    masses = [(int(mean * denominator), size) for mean, size in blocks]
    coefficients = Counter({0: 1})
    for mass, size in masses:
        expanded = Counter()
        for degree, count in coefficients.items():
            for occupation in range(size + 1):
                expanded[degree + mass * occupation] += count
        coefficients = expanded
    total = sum(mass * size for mass, size in masses)
    dimension = sum(coefficients.values())
    q0 = coefficients[total // 2] if total % 2 == 0 else 0
    assert coefficients == {total - degree: count for degree, count in coefficients.items()}
    phasor = sum(count for degree, count in coefficients.items() if 2 * degree < total)
    return dimension, q0, phasor, phasor - 1


def oracle(weights):
    """Enumerate labelled partitions, refit means, and identify equal surrogates."""
    partitions = labelled_partitions(len(weights))
    assert len(partitions) == len(set(partitions))
    widths = {}
    for partition in partitions:
        fitted = list(map(Fraction, weights))
        for block in partition:
            mean = Fraction(sum(weights[i] for i in block), len(block))
            for i in block:
                fitted[i] = mean
        error = sum((w - mean)**2 for w, mean in zip(weights, fitted))
        # Normalize by multiplicities of the fitted vector, independently of merge().
        blocks = tuple(sorted(Counter(fitted).items()))
        if blocks not in widths:
            widths[blocks] = oracle_width(blocks)
            assert widths[blocks] == direct_width(blocks)
        yield error, blocks, widths[blocks], partition, len(blocks) < len(partition)


def contiguous(row):
    return all(block[-1] - block[0] + 1 == len(block) for block in row[3])


def describe(row):
    error, blocks, (dimension, q0, phasor, skew), partition, _ = row
    return dict(error=str(error), blocks=[[str(m), h] for m, h in blocks],
                labels=partition, D=dimension, q0=q0, r_H=phasor, r_T=skew)


def check():
    totals = Counter()
    per_n = {}
    witness = None
    worst = (Fraction(0), None)
    for n, bell in [(4, 15), (5, 52), (6, 203), (7, 877)]:
        counts = Counter()
        assert len(labelled_partitions(n)) == bell
        for weights in combinations_with_replacement(ALPHABET, n):
            counts["inputs"] += 1
            rows = list(oracle(weights))
            counts["labelled_partitions"] += len(rows)
            counts["equal_mean_merges"] += sum(row[-1] for row in rows)
            counts["noncontiguous_partitions"] += sum(
                not contiguous(row) for row in rows)
            intervals = [row for row in rows if contiguous(row)]
            grids = [grid(n, eta) for eta in TOLERANCES]
            programs = [interval_dp(weights, exponents) for exponents in grids]
            rows.sort(key=lambda row: row[0])
            for budget in sorted({row[0] for row in rows}):
                feasible = [row for row in rows if row[0] <= budget]
                minimum = min(row[2][0] for row in feasible)
                min_width = min(row[2][2] for row in feasible)
                min_skew = min(row[2][3] for row in feasible)
                tied = [row for row in feasible if row[2][0] == minimum]
                best_product_width = min(row[2][2] for row in tied)
                counts["budgets"] += 1
                counts["product_ties"] += len({row[1] for row in tied}) > 1
                counts["product_ties_with_width_variation"] += (
                    len({row[2][2] for row in tied}) > 1)
                counts["strict_best_product_width_gaps"] += best_product_width > min_width
                if best_product_width > min_width and witness is None:
                    representatives = {}
                    for row in tied:
                        representatives.setdefault(row[1], row)
                    witness = dict(weights=weights, budget=str(budget),
                                   product_optimal_labelled_partitions=len(tied),
                                   product_optima=[describe(representatives[key])
                                                   for key in sorted(representatives)],
                                   width_optimum=describe(next(
                                       row for row in feasible if row[2][2] == min_width)))
                for eta, frontier, exponents in zip(TOLERANCES, programs, grids):
                    cost, (error, cuts) = next(row for row in frontier if row[1][0] <= budget)
                    rounded_costs = [sum(exponents[len(block)] for block in row[3])
                                     for row in intervals if row[0] <= budget]
                    assert cost == min(rounded_costs)
                    counts["dp_rounded_cost_ties"] += rounded_costs.count(cost) > 1
                    chosen = [weights[i:j] for i, j in zip((0, *cuts), cuts)]
                    assert cost == sum(exponents[len(block)] for block in chosen)
                    blocks = merge((Fraction(sum(block), len(block)), len(block))
                                   for block in chosen)
                    refit_error = sum((w - Fraction(sum(block), len(block)))**2
                                      for block in chosen for w in block)
                    assert refit_error == error <= budget
                    assert any(row[1] == blocks and row[0] == error for row in feasible)
                    dimension, _, phasor, skew = direct_width(blocks)
                    raw_dimension = prod(len(block) + 1 for block in chosen)
                    assert minimum <= dimension <= raw_dimension <= (1 + eta) * minimum
                    assert dimension <= 4 * phasor and 2 * phasor <= dimension
                    assert min_width <= phasor <= 2 * (1 + eta) * min_width
                    assert min_skew <= skew
                    assert skew + 1 <= 2 * (1 + eta) * (min_skew + 1)
                    counts["dp_comparisons"] += 1
                    counts["dp_exact_budget_hits"] += error == budget
                    counts["positive_exact_budget_hits"] += error == budget > 0
                    counts["dp_width_gaps"] += phasor > min_width
                    ratio = Fraction(dimension, minimum)
                    if ratio > worst[0]:
                        worst = ratio, dict(weights=weights, budget=str(budget), eta=str(eta),
                                            D=dimension, minimum=minimum)
        totals.update(counts)
        per_n[n] = dict(counts)
    return dict(schema=1, alphabet=ALPHABET, eta=list(map(str, TOLERANCES)), per_n=per_n,
                totals=dict(totals), first_width_gap=witness,
                worst_product_ratio=dict(ratio=str(worst[0]), case=worst[1]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("run with assertions enabled")
    certificate = json.dumps(check(), indent=2, sort_keys=True) + "\n"
    if args.check:
        if Path(__file__).with_name("certificate.json").read_bytes() != certificate.encode():
            raise SystemExit("certificate mismatch")
        print("certificate matches")
    else:
        print(certificate, end="")
