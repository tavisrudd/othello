#!/usr/bin/env python3
"""Exact specialization and arithmetic checks using the Python standard library."""

from fractions import Fraction


def parameter(u):
    return (5 * u**2 - 729) / (u**2 - 5)


def curve(z):
    d = z - 5
    return (
        -27 * d**2 * (z + 27) * (z + 243),
        54 * d**3 * (z + 27) * (z**2 - 486 * z - 19683),
    )


def reduce(value, p):
    value = Fraction(value)
    return value.numerator * pow(value.denominator, -1, p) % p


def square_roots(value, p):
    return [r for r in range(p) if r * r % p == value % p]


def point_count(a, b, p):
    return 1 + sum(len(square_roots(x**3 + a * x + b, p)) for x in range(p))


def twisted_norm_one_frobenius(p, trace):
    # For eigenvalues alpha,beta with alpha*beta=p, pair eigenvalues
    # p^(j-2)*alpha^(5-2*j), p^(j-2)*beta^(5-2*j), j=0,1,2.
    power_sums = [2, trace]
    for k in range(2, 6):
        power_sums.append(trace * power_sums[-1] - p * power_sums[-2])
    det = 1
    for j in range(3):
        det *= 1 + p - pow(p, j - 2, 7) * power_sums[5 - 2 * j]
        det %= 7
    return det

def check_second_graph_fibre():
    u = Fraction(3, 2)
    z = parameter(u)
    w = parameter(27 / u)
    c = 3 * u / z
    assert z == 261 and w == Fraction(81, 29)
    assert w == 729 / z and c == Fraction(1, 58)
    a, b = curve(z)
    discriminant = -16 * (4 * a**3 + 27 * b**2)
    assert discriminant == 2**12 * 3**12 * z**3 * (z + 27)**2 * (z - 5)**6
    assert (a, b) == (-3024 * 96**4, -26136 * 96**6)
    print(f"u={u}; z={z}; w={w}; c={c}; short-to-minimal scale=96")
    for p, expected in [(7, 9), (11, 12), (167, 168), (223, 231)]:
        aa, bb = reduce(a, p), reduce(b, p)
        assert reduce(discriminant, p) != 0
        count = point_count(aa, bb, p)
        assert count == expected
        print(f"p={p}; target short coefficients=({aa},{bb}); #E={count}")
        if p in (167, 223):
            assert count % 7 == 0 and count % 49 != 0 and p % 7 != 1
            z_markings = square_roots(reduce(z, p), p)
            w_markings = square_roots(reduce(w, p), p)
            assert len(z_markings) == len(w_markings) == 2
            assert all(s not in (0, 1) for s in z_markings + w_markings)
            print(f"p={p}; z-markings={z_markings}; w-markings={w_markings}")
        if p == 11:
            trace = 12 - count
            det = twisted_norm_one_frobenius(p, trace)
            assert det == 6
            print(f"a_11={trace}; det(1-F) mod 7={det}")


if __name__ == "__main__":
    check_second_graph_fibre()
