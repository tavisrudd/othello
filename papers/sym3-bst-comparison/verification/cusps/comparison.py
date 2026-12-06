"""Run the finite candidate test specified in candidates.org using outward enclosures."""

from fractions import Fraction as F
from pathlib import Path
from math import ceil, floor
import json, re
from flint import acb, arb, ctx

ctx.prec = 500
base = Path(__file__).resolve().parent
trans = base.parent / "data" / "transport"
lvalue = base.parent / "data" / "lvalue"


def extract(file, key):
    line = next(l for l in file.read_text().splitlines() if l.startswith(key))
    return arb(re.search(r"= (\[[^\]]+\])", line).group(1))


A = extract(trans / "transport.out", "AA at a=10/3, s=2/sqrt3, real path:")
B = extract(trans / "transport.out", "A at a'=-19/3, s=5i/sqrt3, via +1.6:")
C = extract(trans / "mixed.out", "AB at t=5/2 (a=10/3), path via -3/2+1.5i")
orders = json.loads((base / "orders.json").read_text())
cor = [
    sum(arb(int(p)).log() * v for p, v in row.items())
    for row in orders["signed_target_log_corrections"]
]
aa, bb, ab = (-A + cor[0]) / 4, 16 * (-B + cor[1]), (-C + cor[2]) / 4
R = aa * bb - ab**2
assert aa > 0 and R > 0
up = 2 * acb(arb(3) / 16).elliptic_k().real
um = 2 * acb(arb(13) / 16).elliptic_k().real
omega = up * um**3 / (2 * arb.pi())
leg = next(
    l
    for l in (lvalue / "ergodis-value.out").read_text().splitlines()
    if l.startswith("derivative order=2")
)
l, u = re.search(r"L=\[([^,]+),([^\]]+)\]", leg).groups()
q = arb(l).union(arb(u)) / (2 * omega * R)
pari = arb(
    re.search(r"L''\(2\) = (\S+)", (lvalue / "lvalue.out").read_text()).group(1)
) / (2 * omega * R)


def fraction(v):
    a, b = v.man_exp()
    return F(int(a)) * F(2) ** int(b)


lo, hi = fraction(q.lower()), fraction(q.upper())


def simplest(l, r):
    # Smallest-denominator fraction in a positive closed interval.
    n = ceil(l)
    if n <= r:
        return F(n)
    k = floor(l)
    return k + 1 / simplest(1 / (r - k), 1 / (l - k))


nearest = simplest(lo, hi)
cap = 10**8
# Distinct reduced fractions with denominators <= cap differ by at least cap^-2.
assert hi - lo < F(1, cap**2)
match = nearest if max(nearest.numerator, nearest.denominator) <= cap else None
check = None
if match:
    # Parity test away from 2 and 3: v_13(c_13) = -1 (Dummigan-Watkins, Prop. 4.2).
    z = 13 * match
    from math import isqrt

    def square_away(n):
        for p in (2, 3):
            while n % p == 0:
                n //= p
        return isqrt(n) ** 2 == n

    check = square_away(z.numerator) and square_away(z.denominator)
print(
    json.dumps(
        {
            "H_C": {"AA": aa.str(39), "AB": ab.str(39), "BB": bb.str(39)},
            "R": R.str(40),
            "primitive_real": up.str(50),
            "primitive_imaginary_magnitude": um.str(50),
            "Omega": omega.str(50),
            "q_certified": q.str(28),
            "q_lower_dyadic": str(lo),
            "q_upper_dyadic": str(hi),
            "q_using_numerical_PARI": pari.str(48),
            "match": str(match) if match else None,
            "least_denominator_fraction": str(nearest),
            "conditional_square_class": check,
            "numerical_difference_from_match": (
                pari - arb(match.numerator) / match.denominator
            ).str(44)
            if match
            else None,
        },
        indent=2,
    )
)
