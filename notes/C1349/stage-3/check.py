"""Verify the two Stage 3 valuation profiles using the frozen Stage 2 comparison."""
from fractions import Fraction
import json
from pathlib import Path
from subprocess import check_output

REV = "97cfe2aee"
PATH = "notes/C1349/period-comparison/comparison.json"
ROOT = Path(__file__).resolve().parents[3]
data = json.loads(check_output(["git", "-C", ROOT, "show", f"{REV}:{PATH}"]))
bounds = tuple(map(Fraction, data["twice_Omega_R"]))
primes = (2, 3, 5, 17, 29)
tate = Fraction(3240, 29**3)
base = 8 * 2 * tate * 8 / 4
assert base == Fraction(2**8 * 3**4 * 5, 29**3)

def valuation(x, prime):
    def multiplicity(n):
        exponent = 0
        while n % prime == 0:
            n //= prime
            exponent += 1
        return exponent
    return multiplicity(x.numerator) - multiplicity(x.denominator)

# q, valuations before the unknown powers, formal witness (I,j2,j5,k2,k3,s)
cases = [
    (Fraction(405, 29**3), (8, 0, 0, 0, 0), (48, 0, 0, 0, 2, 1)),
    (Fraction(289, 17400), (11, 5, 3, -2, -2), (43200, 0, 1, 1, 1, (17*29)**2)),
]
targets = dict(data["shape_first"])
for q, expected, (index, j2, j5, k2, k3, size) in cases:
    profile = tuple(valuation(base / q, p) for p in primes)
    assert profile == expected
    product = Fraction(1)
    for p, e in zip(primes, expected):
        product *= Fraction(p)**e
    assert base / q == product
    assert q * index**2 == base * 2**(k2+j2) * 3**k3 * 5**j5 * size
    assert index % 12 == 0 and index % 7 and index % 5**j5 == 0
    low, high = map(Fraction, targets[str(q)])
    assert low <= q*bounds[0] <= q*bounds[1] <= high
    print(q, "exponents", *profile, "predicted derivative", *targets[str(q)])
first, second = (case[0] for case in cases)
assert first == tate / 8 and second - first == Fraction(49, 14633400)
target_gap = Fraction(targets[str(second)][0]) - Fraction(targets[str(first)][1])
assert target_gap > Fraction(4, 1000)
print("PASS: distinct target bands, difference in q", second - first)
