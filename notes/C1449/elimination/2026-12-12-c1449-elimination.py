"""Regenerate or verify the seven exact phasor recurrence certificates."""

import argparse
import json
from collections import Counter
from functools import reduce
from itertools import product
from math import comb, prod
from pathlib import Path

from flint import fmpz_poly as Poly

WEIGHTS = (
    (1, 1), (1, 2), (1, 2, 3), (1, 1, 1, 1),
    (3, 1, 1, 1, 10), (1, 2, 4, 7), (1, 1, 2, 2, 4),
)
M = Poly([0, 1])
LAST_M = 24
CERTIFICATE = Path(__file__).with_suffix(".json")


def exact_div(numerator, denominator):
    quotient, remainder = divmod(numerator, denominator)
    assert not remainder
    return quotient


def primitive(row):
    common = reduce(Poly.gcd, row)
    return [exact_div(entry, common) for entry in row]


def eliminate(rows):
    """Carry row-operation coefficients through fraction-free elimination."""
    size = len(rows)
    pivots = []
    for index, row in enumerate(rows):
        augmented = row + [Poly(int(index == j)) for j in range(size)]
        for column, pivot in pivots:
            if augmented[column]:
                augmented = primitive([
                    pivot[column] * a - augmented[column] * b
                    for a, b in zip(augmented, pivot)
                ])
        column = next((j for j, value in enumerate(augmented[:len(row)]) if value), None)
        if column is None:
            return augmented[len(row):index + len(row) + 1]
        pivots.append((column, augmented))
    raise AssertionError("no scalar relation at the proposed span")


def step_denominators(n, offset):
    return {level: 2*M + offset + level
            for level in range((offset % 2), n + 1, 2)}


def denominators(n, span):
    steps = [step_denominators(n, offset) for offset in range(2*span + 1)]
    prefixes = [prod((prod(step.values()) for step in steps[:2*j + 1]), start=Poly(1))
                for j in range(span + 1)]
    return steps, prefixes


def occupation_rows(groups, steps):
    """Pull the scalar output back from 2m+2j to the odd index 2m-1."""
    counts = tuple(groups.values())
    states = list(product(*(range(count + 1) for count in counts)))
    levels = {state: sum(state) for state in states}
    edges = {}
    for state in states:
        edges[state] = []
        for i, (weight, count, k) in enumerate(zip(groups, counts, state)):
            if k < count:
                edges[state].append((state[:i] + (k + 1,) + state[i+1:], 2*weight*(count-k)))
            if k:
                edges[state].append((state[:i] + (k - 1,) + state[i+1:], 2*weight*k))
    for end in range(0, len(steps), 2):
        row = {(0,) * len(counts): Poly(1)}
        for step in reversed(steps[:end + 1]):
            next_row = {}
            for state, value in row.items():
                scaled = value * prod(d for level, d in step.items() if level != levels[state])
                for neighbor, factor in edges[state]:
                    next_row[neighbor] = next_row.get(neighbor, Poly()) + factor * scaled
            row = next_row
        yield [row.get(state, Poly()) for state in states if levels[state] % 2]


def check_labelled_identity(weights, coefficients, steps, prefixes):
    """Propagate each labelled odd basis state forward and clear denominators."""
    n = len(weights)
    span = len(coefficients) - 1
    # Convert a_(m+j) = ((m+j)!)² b_(m+j) back to Taylor coefficients.
    scales = [
        coefficients[j] * prod((M+k)**2 for k in range(1, j+1))
        * exact_div(prefixes[span], prefixes[j])
        for j in range(span+1)
    ]
    for initial in range(1 << n):
        if initial.bit_count() % 2 == 0:
            continue
        state = [Poly(int(mask == initial)) for mask in range(1 << n)]
        residual = Poly()
        for offset, step in enumerate(steps[:2*span + 1]):
            state = [
                prod(d for level, d in step.items() if level != mask.bit_count())
                * sum(2*w * state[mask ^ (1 << i)] for i, w in enumerate(weights))
                if mask.bit_count() % 2 == offset % 2 else Poly()
                for mask in range(1 << n)
            ]
            if offset % 2 == 0:
                residual += scales[offset//2] * state[0]
        assert not residual, (weights, initial, residual)


def moment(weights, m):
    """Direct phase expansion, summing over labelled multinomial counts."""
    if len(weights) == 1:
        return weights[0]**(2*m)
    return sum(comb(m, k)**2 * weights[0]**(2*k) * moment(weights[1:], m-k)
               for k in range(m+1))


def calculate(weights):
    groups = Counter(sorted(weights))
    frequencies = Counter(
        sum((count-2*k)*weight for (weight, count), k in zip(groups.items(), state))
        for state in product(*(range(count+1) for count in groups.values()))
    )
    span = sum(count for freq, count in frequencies.items() if freq > 0)
    steps, prefixes = denominators(len(weights), span)
    rows = [[entry * exact_div(prefixes[-1], prefixes[j]) for entry in row]
            for j, row in enumerate(occupation_rows(groups, steps))]
    relation = eliminate(rows)
    coefficients = primitive([
        entry * prod((M+k)**2 for k in range(j+1, len(relation)))
        for j, entry in enumerate(relation)
    ])
    assert len(coefficients) == span+1 and coefficients[0] and coefficients[-1]
    if coefficients[-1].leading_coefficient() < 0:
        coefficients = [-entry for entry in coefficients]
    check_labelled_identity(weights, coefficients, steps, prefixes)
    moments = [moment(weights, m) for m in range(LAST_M + span + 1)]
    residuals = [sum(p(m)*moments[m+j] for j, p in enumerate(coefficients))
                 for m in range(LAST_M+1)]
    assert not any(residuals), (weights, residuals)
    degree = max(p.degree() for p in coefficients)
    leading = Poly([p[degree] for p in coefficients])
    frequency_polynomial = prod(
        (M - freq**2)**count for freq, count in frequencies.items() if freq > 0
    )
    assert leading == coefficients[-1][degree] * frequency_polynomial
    return {
        "weights": weights, "span": span,
        "frequency_multiplicities_nonnegative": sorted(
            (freq, count) for freq, count in frequencies.items() if freq >= 0),
        "coefficients_ascending": [[int(c) for c in p.coeffs()] for p in coefficients],
        "leading_degree_coefficients": [int(p[degree]) for p in coefficients],
        "direct_moments_m1_to_m3": moments[1:4],
        "m0_residual": int(residuals[0]),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    cases = [calculate(weights) for weights in WEIGHTS]
    header = {"schema": 1, "direct_check_last_m": LAST_M}
    payload = json.dumps(header, sort_keys=True)[:-1] + ', "cases": [\n'
    payload += ",\n".join(json.dumps(case, sort_keys=True) for case in cases) + "\n]}\n"
    if args.check:
        assert CERTIFICATE.read_bytes() == payload.encode(), "certificate differs"
    else:
        CERTIFICATE.write_bytes(payload.encode())
    labelled = sum(2**(len(weights)-1) for weights in WEIGHTS)
    print(f"{labelled} labelled row entries, {len(cases)} leading polynomials, "
          f"and {len(cases)*(LAST_M+1)} direct recurrence evaluations passed")


if __name__ == "__main__":
    main()
