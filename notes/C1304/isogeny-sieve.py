"""Reproduce the four Frobenius obstructions for the parameter 25."""

from fractions import Fraction
import json
from math import prod


PARAMETER = 25
GOOD_PRIMES = (7, 11, 13, 17)
PROGRESSION_PRIMES = (7, 13, 17)
ISOGENY_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 37, 43, 67, 163)


def legendre(value, prime):
    residue = pow(value % prime, (prime - 1) // 2, prime)
    return -1 if residue == prime - 1 else residue


def verify():
    t = PARAMETER
    j = Fraction(-19683, t**2 * (16 * t**2 - 27))
    k = j / (j - 1728)
    rows = []
    covered = set()
    for q in GOOD_PRIMES:
        k_mod = k.numerator * pow(k.denominator, -1, q) % q
        a, b = -3 * k_mod, -2 * k_mod
        c, d = -243, 1728 * t**2 - 1458
        assert (4 * a**3 + 27 * b**2) % q and (4 * c**3 + 27 * d**2) % q
        trace = -sum(legendre(x**3 + a*x + b, q) for x in range(q))

        # Count affine points on the manuscript's model directly, including y=0.
        count = sum((y*y - x**3 - c*x - d) % q == 0
                    for x in range(q) for y in range(q))
        pencil_trace = q - count
        assert trace**2 == pencil_trace**2
        excluded = []
        for ell in ISOGENY_PRIMES:
            if ell == q:
                continue
            rootless = all((x*x - trace*x + q) % ell for x in range(ell))
            if ell == 2:
                independent = pencil_trace % 2 == 1  # q is odd
            else:
                independent = legendre(pencil_trace**2 - 4*q, ell) == -1
            assert rootless == independent
            if rootless:
                excluded.append(ell)
        if q in PROGRESSION_PRIMES:
            covered.update(excluded)
        rows.append(dict(prime=q, trace=trace, pencil_trace=pencil_trace,
                         excluded=excluded))
    assert covered == set(ISOGENY_PRIMES)
    return dict(parameter=t, modulus=5 * prod(PROGRESSION_PRIMES),
                progression_primes=PROGRESSION_PRIMES, rows=rows)


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True, indent=2))
