"""Verify the good-prime repairs in the two split residue branches."""

from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import comb, gcd
from pathlib import Path
import re
import sys

# Coefficients of the homogeneous cubic in order (numerator, denominator).
CUBIC = (
    ("xxx", 1, 0), ("xxy", 1, -3), ("xyy", -2, -3), ("yyy", -1, 0),
    ("xzz", 0, 3), ("yzz", -1, 0), ("xww", 1, 0), ("yww", 1, 3),
    ("zwv", 2, 0), ("xvv", -1, -3), ("yvv", 0, -3),
)
VARIABLES = "xyzwv"
MARKINGS = {"A": ((0, -1), (1, 0)), "B": ((-3, 6), (14, -1))}
EXCLUDED = {2, 3, 7, 11}


def norm(pair):
    a, b = pair
    return a*a + a*b + 3*b*b


def dyadic_order(value):
    def trailing_zeros(integer):
        integer = abs(integer)
        return (integer & -integer).bit_length() - 1

    assert value
    return trailing_zeros(value.numerator) - trailing_zeros(value.denominator)


def affine_abscissae(polynomial, center):
    scale = 24**2
    offset = scale*center - 192
    coefficients = {}
    for exponents, coefficient in polynomial.items():
        for powers in product(*(range(n + 1) for n in exponents)):
            term = coefficient
            for exponent, power in zip(exponents, powers, strict=True):
                term *= comb(exponent, power) * scale**power * offset**(exponent - power)
            coefficients[powers] = coefficients.get(powers, 0) + term
    return {powers: value for powers, value in coefficients.items() if value}


def weighted_order(coefficients, weight):
    return min(dyadic_order(value) + weight*sum(powers)
               for powers, value in coefficients.items())


def sparse_rank(mark, prime, root):
    n, d = [a + b * root for a, b in MARKINGS[mark]]
    columns = {
        letters: index
        for index, letters in enumerate(combinations_with_replacement(range(5), 6))
    }
    pivots = {}
    for variable in VARIABLES:
        for prefix in combinations_with_replacement(range(5), 4):
            row = {}
            for letters, slope, constant in CUBIC:
                if variable not in letters:
                    continue
                derivative = tuple(map(VARIABLES.index, letters.replace(variable, "", 1)))
                column = columns[tuple(sorted(prefix + derivative))]
                value = letters.count(variable) * (slope*n + constant*d) % prime
                if value:
                    row[column] = value
            while row:
                pivot = min(row)
                value = row[pivot]
                if pivot not in pivots:
                    inverse = pow(value, -1, prime)
                    pivots[pivot] = {column: x * inverse % prime for column, x in row.items()}
                    break
                for column, x in pivots[pivot].items():
                    reduced = (row.get(column, 0) - value*x) % prime
                    if reduced:
                        row[column] = reduced
                    else:
                        row.pop(column, None)
    return len(pivots), n % prime, d % prime


def main(transcript, native_path):
    original = transcript.read_text()
    native = {}
    for line in native_path.read_text().splitlines():
        mark, prime, rank = line.split()
        native[mark, int(prime)] = int(rank)
    for mark, (numerator, denominator) in MARKINGS.items():
        norms = norm(numerator), norm(denominator)
        assert gcd(*norms) == 1
        multiplier = pow(norms[0], -1, norms[1]) if norms[1] > 1 else 0
        other = (1 - multiplier*norms[0]) // norms[1]
        assert multiplier*norms[0] + other*norms[1] == 1
        print(f"{mark} parameter norms {norms[0]} {norms[1]} Bezout {multiplier} {other}")

        factors = {
            int(p): int(e) for p, e in re.findall(
                rf"^{mark} minor gcd factor (\d+) (\d+)$", original, flags=re.MULTILINE
            )
        }
        assert f"{mark} remaining cofactor 1" in original.splitlines()
        assert len(re.findall(rf"^{mark} minor \d+ decimal length ", original, re.MULTILINE)) == 6
        repairs = sorted(factors.keys() - EXCLUDED)
        print(f"{mark} good-prime repairs {' '.join(map(str, repairs))}")
        for prime in repairs:
            roots = [b for b in range(prime) if (b*b - b + 3) % prime == 0]
            assert len(roots) == 2
            total = 0
            for root in roots:
                rank, n, d = sparse_rank(mark, prime, root)
                assert rank == 210 and (n or d)
                total += rank
                print(f"{mark} p={prime} b={root} numerator={n} denominator={d} rank={rank}")
            assert total == native[mark, prime] == 420

    # The marked three-kernel abscissa and its content in the good dyadic chart.
    z = -11
    x = Fraction(-9*(z - 5)*(z + 27) + 192, 24**2)
    assert x == Fraction(13, 3)
    assert x - 3 == Fraction(4, 3)
    old_order = min(0, dyadic_order(x))
    shift_order = dyadic_order(x - 3)
    scale_order = Fraction(4, 3)  # kappa^2 = pi^4, pi^3 = 2.
    new_order = min(shift_order, scale_order)
    assert new_order == scale_order
    print(f"dyadic three-kernel abscissa x={x}, translated x-3={x-3}")
    print(f"linear-factor Gauss order {old_order} -> {new_order}; good abscissa order {shift_order-scale_order}")


    # The paper's scaled coordinate has X = 24^2*x - 192.
    assert 24**2*x - 192 == 2304
    centered_sum = {(1, 0): 1, (0, 1): 1, (0, 0): -3072}
    centered = affine_abscissae(centered_sum, 3)
    uncentered = affine_abscissae(centered_sum, 0)
    assert centered == {(1, 0): 576, (0, 1): 576}
    assert uncentered == {(1, 0): 576, (0, 1): 576, (0, 0): -3456}
    assert weighted_order(uncentered, scale_order) == 7
    assert weighted_order(centered, scale_order) == Fraction(22, 3)
    assert min(dyadic_order(192), dyadic_order(3072)) == 6
    print("affine control X1+X2-3072: uncentered constant -3456, centered constant 0")
    print("affine control termwise lower bound 6, combined uncentered order 7, centered order 22/3")


if __name__ == "__main__":
    main(*(Path(arg) for arg in sys.argv[1:]))
