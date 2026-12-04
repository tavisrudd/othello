#!/usr/bin/env python3
"""Replay the finite arithmetic in the global torsion calculation."""

import argparse
import json
import subprocess
from fractions import Fraction
from itertools import product
from math import comb, gcd, prod


def cubic(x):
    return x**3 - x**2 - 77*x + 289


def symmetric_matrix(matrix):
    """Columns are images of x^(5-i) y^i in the symmetric quotient."""
    a, b, c, d = matrix
    coefficients = [[0] * 6 for _ in range(6)]
    for i in range(6):
        for j in range(6 - i):
            for k in range(i + 1):
                coefficients[j + k][i] += (
                    comb(5 - i, j) * comb(i, k)
                    * a**(5 - i - j) * c**j * b**(i - k) * d**k
                )
    return coefficients


def fixed(vector, equations):
    return all(sum(a*b for a, b in zip(row, vector)) % 4 == 0 for row in equations)


def equations(matrix, dual):
    a, b, c, d = matrix
    det = (a*d - b*c) % 4
    sym = symmetric_matrix(matrix)
    if dual:
        # S(g)^t f = det(g) f is equivalent to det(g) S(g)^(-t) f = f.
        return [[sym[j][i] - det*(i == j) for j in range(6)] for i in range(6)]
    return [[sym[i][j] - (i == j) for j in range(6)] for i in range(6)]


def native_rank(driver, rows):
    entries = " ".join(str(x % 2) for row in rows for x in row)
    result = subprocess.run(
        [driver], input=f"2 {len(rows)} {len(rows[0])} {entries}\n",
        text=True, capture_output=True, check=True,
    )
    return int(result.stdout)


def native_kernel_size(driver, rows):
    rank = native_rank(driver, rows)
    count = 0
    for low_bits in product(range(2), repeat=6):
        image = [sum(a*b for a, b in zip(row, low_bits)) for row in rows]
        if any(x % 2 for x in image):
            continue
        # Solve A high_bits = -A low_bits / 2 modulo 2.
        augmented = [row + [-x//2] for row, x in zip(rows, image)]
        if native_rank(driver, augmented) == rank:
            count += 2**(6 - rank)
    return count


def frobenius(p):
    cubic_values = [cubic(x) % p for x in range(p)]
    points = 1 + sum((y*y - cubic(x)) % p == 0 for x, y in product(range(p), repeat=2))
    trace = p + 1 - points
    power_traces = [2, trace]
    for _ in range(2, 6):
        power_traces.append(trace*power_traces[-1] - p*power_traces[-2])
    factors = [p*p*(1 + p) - p**i*power_traces[5 - 2*i] for i in range(3)]
    determinant = Fraction(prod(factors), p**6)
    return {
        "prime": p,
        "cubic_values": cubic_values,
        "elliptic_points": points,
        "power_traces": power_traces,
        "determinant": [determinant.numerator, determinant.denominator],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--native-rank-driver")
    args = parser.parse_args()
    frobenius_3, frobenius_19 = [frobenius(p) for p in (3, 19)]
    numerator_3 = frobenius_3["determinant"][0]
    numerator_19 = frobenius_19["determinant"][0]
    assert gcd(numerator_3, numerator_19) == 4
    assert numerator_3 % 19 != 0 and numerator_19 % 3 != 0
    assert all(frobenius_3["cubic_values"])

    outputs = []
    generators = [(1, 1, 0, 1), (0, 1, 1, 0), (3, 0, 0, 1)]
    group = [m for m in product(range(4), repeat=4) if (m[0]*m[3] - m[1]*m[2]) % 2]
    assert len(group) == 96
    for dual in [False, True]:
        rows = [row for g in generators for row in equations(g, dual)]
        all_rows = [row for g in group for row in equations(g, dual)]
        if args.native_rank_driver:
            assert native_kernel_size(args.native_rank_driver, rows) == 2
        vectors = [v for v in product(range(4), repeat=6) if fixed(v, rows)]
        assert vectors == [v for v in product(range(4), repeat=6) if fixed(v, all_rows)]
        assert len(vectors) == 2 and all(all(x % 2 == 0 for x in v) for v in vectors)
        outputs.append(vectors)

    print(json.dumps({
        "frobenius": [frobenius_3, frobenius_19],
        "primal_fixed_mod_4": outputs[0],
        "dual_fixed_mod_4": outputs[1],
    }, sort_keys=True))


if __name__ == "__main__":
    main()
