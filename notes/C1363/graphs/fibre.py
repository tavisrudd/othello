"""C1363 fibre constants: u = 9/5, z = 405, w = 9/5, c = 3u/z = 1/75.

The family quotient C_z (z = 405) is y^2 = x^3 + 360^4(-72) x + 360^6(-36), so the
scale 360 identifies it with the minimal model [0,0,0,-72,-36] (6480 in PARI's labels).
PRIMES are the auxiliary graph primes and MARKINGS the positive square roots of z, w
used (both signs are measured).  The detector of each prime is Paper B's for p mod 7.
"""
from fractions import Fraction

U = Fraction(9, 5)
Z = (5*U*U - 729) / (U*U - 5)
W = 729 / Z
C = 3*U / Z
TARGET = (-72, -36)
SCALE = 360
PRIMES = (149, 401, 419)
DETECTORS = {2: [5, 5, 2, 0, 1], 6: [0, 2, 2, 5, 3]}   # Paper B rows at 23, 653 and 97
assert Z == 405 and W == Fraction(9, 5) and C == Fraction(1, 75)


def mod(q, p):
    q = Fraction(q)
    return q.numerator * pow(q.denominator, -1, p) % p


def markings(p):
    out = {}
    for source, value in (("z", Z), ("w", W)):
        v = mod(value, p)
        roots = [x for x in range(1, (p + 1) // 2) if x * x % p == v]
        assert len(roots) == 1, (p, source, roots)
        out[source] = roots[0]
    return out


MARKINGS = {p: markings(p) for p in PRIMES}
