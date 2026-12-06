"""Enclose primitive periods for y²=x³+26136x+20555964; no analytic inputs.

Run only after the task's native Ergodis and Evolve prerequisites.
Adapted from papers/sym5-fano-heights/verification/period.py, using the
same negative-discriminant primitive eigencycles and differential dx/(2y).
Omega = u_plus**6 * abs_u_minus**3 / (2*pi)**3, as in the seed.
The supplied Weierstrass equation and differential are the fixed input;
minimality is an external arithmetic prerequisite, not checked here.
Dependencies: Python 3 standard library only. Prints exact outward endpoints.
"""
from dataclasses import dataclass
from fractions import Fraction
from math import isqrt

SCALE = 10**60


def ceil_div(a, b):
    return -((-a) // b)


@dataclass(frozen=True)
class Interval:
    """Endpoints are integers in units of 10^-60."""
    lo: int
    hi: int

    def __post_init__(self):
        assert self.lo <= self.hi

    def __add__(self, other):
        return Interval(self.lo + other.lo, self.hi + other.hi)

    def __sub__(self, other):
        return Interval(self.lo - other.hi, self.hi - other.lo)

    def __mul__(self, other):
        products = [a * b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return Interval(min(products) // SCALE, ceil_div(max(products), SCALE))

    def __truediv__(self, other):
        assert other.lo > 0
        ratios = [(a * SCALE, b) for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return Interval(min(a // b for a, b in ratios), max(ceil_div(a, b) for a, b in ratios))

    def sqrt(self):
        assert self.lo >= 0
        lo = isqrt(self.lo * SCALE)
        hi = isqrt(self.hi * SCALE)
        return Interval(lo, hi + (hi * hi < self.hi * SCALE))

    def __pow__(self, n):
        assert n >= 0
        value = integer(1)
        for _ in range(n):
            value = value * self
        return value


def integer(n):
    return Interval(n * SCALE, n * SCALE)


def enclose_fractions(lo, hi):
    return Interval(lo.numerator * SCALE // lo.denominator,
                    ceil_div(hi.numerator * SCALE, hi.denominator))


def arctan_inverse(q, terms=55):
    partial = sum((Fraction((-1)**i, (2*i + 1) * q**(2*i + 1)) for i in range(terms)), Fraction())
    next_term = Fraction((-1)**terms, (2*terms + 1) * q**(2*terms + 1))
    return enclose_fractions(min(partial, partial + next_term), max(partial, partial + next_term))


def agm(a, b):
    for _ in range(12):
        a, b = (a + b) / integer(2), (a * b).sqrt()
    return Interval(min(a.lo, b.lo), max(a.hi, b.hi))


def negative_real_root():
    # For t=-r, t³+26136t-20555964 is strictly increasing for t >= 0.
    def polynomial(t):
        return t**3 + 26136 * t * SCALE**2 - 20555964 * SCALE**3
    lo, hi = 0, 20555965 * SCALE
    assert polynomial(lo) < 0 < polynomial(hi)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if polynomial(mid) <= 0:
            lo = mid
        else:
            hi = mid
    return Interval(-hi, -lo)


def decimal_endpoint(n):
    sign = "-" if n < 0 else ""
    units, decimals = divmod(abs(n), SCALE)
    return f"{sign}{units}.{decimals:060d}"


def main():
    one, two = integer(1), integer(2)
    assert -4 * 26136**3 - 27 * 20555964**2 < 0
    r = negative_real_root()
    a = (integer(3) * r * r + integer(26136)).sqrt()
    k_squared = (one - integer(3) * r / (two * a)) / two
    assert 0 < k_squared.lo <= k_squared.hi < SCALE
    pi = integer(16) * arctan_inverse(5) - integer(4) * arctan_inverse(239)
    factor = pi / a.sqrt()
    real = factor / agm(one, (one - k_squared).sqrt())
    imaginary = factor / agm(one, k_squared.sqrt())
    omega = real**6 * imaginary**3 / (two * pi)**3
    values = {"r": r, "pi": pi, "u_plus": real, "abs_u_minus": imaginary, "Omega": omega}
    for name, value in values.items():
        print(f"{name}: [{decimal_endpoint(value.lo)}, {decimal_endpoint(value.hi)}]")


if __name__ == "__main__":
    main()
