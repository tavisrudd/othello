"""Exact local lattice factors, torsion and stable-line controls."""

from fractions import Fraction
import math
import runpy
import sys

seed = runpy.run_path(sys.argv[1])
A = seed["A"]
p = 29
# At ell=3 the part of the Tate parameter in the units is a cube.
# All other off-diagonal coefficients allow a tame change of lift.
F = [[(p ** (5 - j) - p**3) * int(i == j) for j in range(5)] for i in range(5)]
fixed = seed["index"]([a + f for a, f in zip(A, F)])
print("inertia order", abs(seed["det"](A)), "fixed torsion", fixed)


def f(x):
    return x**3 - 3024 * x - 26136


assert f(-72) == -6 * 174**2 and 24**3 - 1584 * 24 + 24264 == 2 * 6**2
assert all(f(x) % 13 for x in range(13)) or all(f(x) % 7 for x in range(7))
assert (-1) ** 3 + 336 - 968 == -3 * 211
print("kernel on partner and image on target: square classes 2 and -6")
# Find a Frobenius over the marking field which has no fixed
# vectors on the entire twisted tensor, hence on its symmetric quotient.
for p in range(7, 400):
    if (
        any(p % d == 0 for d in range(2, math.isqrt(p) + 1))
        or pow(29, (p - 1) // 2, p) != 1
    ):
        continue
    trace = -sum(
        0 if f(x) % p == 0 else 1 if pow(f(x) % p, (p - 1) // 2, p) == 1 else -1
        for x in range(p)
    )
    # Degree-six reciprocal roots comprise the pairs det^j*(alpha^(5-2j),beta^(5-2j)).
    t = [2, trace]
    for n in range(2, 6):
        t.append(trace * t[-1] - p * t[-2])
    det = math.prod((p**4 - p ** (j + 2) * t[5 - 2 * j] + p**5) for j in range(3)) % 5
    if det:
        print(
            "split Frobenius for five: prime, trace, cleared determinant mod 5",
            p,
            trace,
            det,
        )
        break
else:
    raise AssertionError
A0, B0, r = -1584, 24264, 24
assert (A0 - 10 * (3 * r * r + A0), B0 - 14 * (5 * r**3 + 3 * A0 * r + 2 * B0)) == (
    -3024,
    -26136,
)
assert 3240 == 2**3 * 3**4 * 5 and fixed == 3240
assert 8 * 8 * 2 * 3240 // 4 == 103680
assert 103680 == 256 * 405
print("Velu quotient equals the minimal target; base scalar numerator", 103680)
for coeffs in [(0, -3024, -26136), (24, -2592, 34848), (-72, -864, -42336)]:
    a, b, c = coeffs
    for prime in (5, 7, 11, 13, 17, 19, 23, 31, 37, 41, 43):
        if all((x**3 + a * x * x + b * x + c) % prime for x in range(prime)):
            print("irreducible monic cubic", coeffs, "no root modulo", prime)
            break
    else:
        raise AssertionError
for z in (Fraction(261), Fraction(81, 29)):
    assert z * z + 22 * z - 7 != 0
print("marking sign ordinate nonzero for both stars")
