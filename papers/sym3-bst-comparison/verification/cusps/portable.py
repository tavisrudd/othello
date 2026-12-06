"""Independent rational bounds for the two-log separation, periods and ratio."""

from fractions import Fraction as Q
from pathlib import Path
from math import ceil, floor, gcd
import json
import re

here = Path(__file__).resolve().parent
old = here.parent / "data"
grid = 10**62


class Bounds:
    def __init__(self, lo, hi=None):
        hi = lo if hi is None else hi
        self.lo = Q(floor(Q(lo) * grid), grid)
        self.hi = Q(ceil(Q(hi) * grid), grid)
        assert self.lo <= self.hi

    def __add__(self, other):
        other = as_bounds(other)
        return Bounds(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Bounds(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-as_bounds(other))

    def __mul__(self, other):
        other = as_bounds(other)
        corners = [a * b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return Bounds(min(corners), max(corners))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = as_bounds(other)
        assert other.lo > 0
        return self * Bounds(1 / other.hi, 1 / other.lo)

    def overlaps(self, other):
        return self.lo <= other.hi and other.lo <= self.hi


def as_bounds(v):
    return v if isinstance(v, Bounds) else Bounds(v)


def printed(s):
    mid, rad = s.strip("[]").split("+/-")
    center = Q(mid.strip() or 0)
    return Bounds(center - Q(rad), center + Q(rad))


def log_integer(p):
    r = Q(p - 1, p + 1)
    v = r
    terms = 530
    total = Q(0)
    for n in range(terms):
        total += v / (2 * n + 1)
        v *= r * r
    return Bounds(2 * total, 2 * total + 2 * v / ((2 * terms + 1) * (1 - r * r)))


def atan_inv(p):
    t = Q(1, p)
    n = 65
    total = sum((-1) ** k * t ** (2 * k + 1) / (2 * k + 1) for k in range(n))
    nxt = (-1) ** n * t ** (2 * n + 1) / (2 * n + 1)
    return Bounds(min(total, total + nxt), max(total, total + nxt))


def twice_k(m, pi):
    term, total = Q(1), Q(0)
    for k in range(700):
        total += term
        term *= m * Q(2 * k + 1, 2 * k + 2) ** 2
    return pi * Bounds(total, total + term / (1 - m))


def incoming(path, prefix):
    line = next(row for row in path.read_text().splitlines() if row.startswith(prefix))
    return printed(re.search(r"= (\[[^\]]+\])", line).group(1))


def check():
    order = json.loads((here / "orders.json").read_text())
    main = json.loads((here / "comparison.json").read_text())
    logs = {p: log_integer(p) for p in (2, 3, 7, 13)}
    diag = json.loads((here / "diagonal.json").read_text())
    ctl = json.loads((here / "diagonal-control.json").read_text())
    for c, target in zip(("-2", "-1"), order["dyadic_diagonals"]):
        x = printed(diag[c]["order_enclosure"])
        assert x.overlaps(printed(ctl[c]["order_enclosure"]))
        assert ceil(2 * x.lo) == floor(2 * x.hi) == 2 * target
    mixed = printed(
        json.loads((here / "mixed-cusp.json").read_text())["log_abs_c_plus"]
    )
    ctrl = printed(
        json.loads((here / "mixed-control.json").read_text())["log_abs_c_plus"]
    )
    p, s = order["p"], order["s"]
    k = -order["mixed_at_seven"]
    lim = 2 * order["N_degree_bound"] + abs(k)
    remainder = mixed - k * logs[7]
    assert mixed.overlaps(ctrl) and remainder.lo <= 0 <= remainder.hi
    alpha = logs[7] / logs[2]
    small = s * alpha - p
    assert gcd(s, p) == 1 and s > lim
    assert lim * max(abs(small.lo), abs(small.hi)) + s * max(
        abs(remainder.lo), abs(remainder.hi)
    ) / logs[2].lo < Q(1, 100)
    pi = 16 * atan_inv(5) - 4 * atan_inv(239)
    real, imag = (twice_k(Q(i, 16), pi) for i in (3, 13))
    omega = real * imag * imag * imag / (2 * pi)
    assert omega.overlaps(printed(main["Omega"]))
    # The period enclosure printed in the paper.
    omega_lo = Q("50.33566216074022234078618286433780697784")
    assert omega_lo <= omega.lo and omega.hi <= omega_lo + Q(1, 10**38)
    trans = old / "transport"
    a = incoming(trans / "transport.out", "AA at a=10/3, s=2/sqrt3, real path:")
    b = incoming(trans / "transport.out", "A at a'=-19/3, s=5i/sqrt3, via +1.6:")
    c = incoming(trans / "mixed.out", "AB at t=5/2 (a=10/3), path via -3/2+1.5i")
    aa = (-a - 512 * logs[2] - 288 * logs[3] + 288 * logs[13]) / 4
    bb = 16 * (-b + 1536 * logs[2] - 288 * logs[3] - 216 * logs[13])
    ab = (-c - 128 * logs[7]) / 4
    det = aa * bb - ab * ab
    assert aa.lo > 0 and det.lo > 0 and det.overlaps(printed(main["R"]))
    # The determinant bound printed in the paper.
    centre, radius = Q("28850.69503841322385966038480655407716724"), Q("2.9e-34")
    assert centre - radius <= det.lo and det.hi <= centre + radius
    cert = (old / "lvalue" / "ergodis-value.out").read_text()
    l, h = re.search(r"derivative order=2 t0=1 L=\[([^,]+),([^\]]+)\]", cert).groups()
    ratio = Bounds(Q(l), Q(h)) / (2 * omega * det)
    lo, hi = (Q(main[k]) for k in ("q_lower_dyadic", "q_upper_dyadic"))
    q = Q(main["match"])
    assert lo <= ratio.lo <= q <= ratio.hi <= hi and hi - lo < Q(1, 10**16)
    assert q == Q(1, 638976)
    # Any other n/d in [lo, hi] has 1/(638976 d) <= hi - lo, so d > 1.5e13.
    assert 1 / (638976 * (hi - lo)) > 15 * 10**12
    # Square class away from 2 and 3: 13q has no prime factor at least 5.
    rest = 13 * q
    for prime in (2, 3):
        while rest.denominator % prime == 0:
            rest *= prime
        while rest.numerator % prime == 0:
            rest /= prime
    assert rest == 1
    # Numerical PARI value, treated as exact, against the same enclosures.
    pari = re.search(r"L''\(2\) = (\S+)", (old / "lvalue" / "lvalue.out").read_text()).group(1)
    numerical = Bounds(Q(pari), Q(pari)) / (2 * omega * det)
    assert max(q - numerical.lo, numerical.hi - q) < Q("2.3e-44")
    print(
        "PASS: three orders, independent periods, definite matrix, unique bounded rational, square class of 13q away from 2 and 3, and numerical PARI agreement"
    )


if __name__ == "__main__":
    check()
