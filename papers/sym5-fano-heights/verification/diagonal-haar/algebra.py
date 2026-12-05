"""Exact Q(sqrt(27)) coefficients and finite polynomial/series arithmetic."""

from dataclasses import dataclass
from fractions import Fraction as F


@dataclass(frozen=True)
class Q:
    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, "a", F(self.a))
        object.__setattr__(self, "b", F(self.b))

    @staticmethod
    def cast(x):
        return x if isinstance(x, Q) else Q(x)

    def __add__(self, x):
        if isinstance(x, Poly):
            return NotImplemented
        x = Q.cast(x)
        return Q(self.a + x.a, self.b + x.b)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.a, -self.b)

    def __sub__(self, x):
        return self + (-x)

    def __rsub__(self, x):
        return Q.cast(x) + (-self)

    def __mul__(self, x):
        if isinstance(x, Poly):
            return NotImplemented
        x = Q.cast(x)
        return Q(self.a * x.a + 27 * self.b * x.b, self.a * x.b + self.b * x.a)

    __rmul__ = __mul__

    def inverse(self):
        n = self.a * self.a - 27 * self.b * self.b
        assert n
        return Q(self.a / n, -self.b / n)

    def __truediv__(self, x):
        if isinstance(x, Poly):
            return NotImplemented
        return self * Q.cast(x).inverse()

    def __rtruediv__(self, x):
        return Q.cast(x) * self.inverse()

    def __pow__(self, n):
        if n < 0:
            return self.inverse() ** (-n)
        out = Q(1)
        base = self
        while n:
            if n & 1:
                out = out * base
            base = base * base
            n //= 2
        return out

    def __eq__(self, x):
        if isinstance(x, Poly):
            return NotImplemented
        try:
            x = Q.cast(x)
        except (TypeError, ValueError):
            return NotImplemented
        return self.a == x.a and self.b == x.b

    def __bool__(self):
        return bool(self.a or self.b)

    def contains(self, x):
        return self == Q.cast(x)

    @property
    def real(self):
        return self

    def rational(self):
        assert self.b == 0
        return self.a

    def mod(self, p, rho):
        def residue(v):
            return v.numerator * pow(v.denominator, -1, p) % p

        return (residue(self.a) + rho * residue(self.b)) % p


class Poly:
    def __init__(self, values=(), precision=None):
        if isinstance(values, Poly):
            data = values.data
        elif isinstance(values, dict):
            data = values
        elif isinstance(values, (int, F, Q)):
            data = {0: values}
        else:
            data = dict(enumerate(values))
        self.precision = precision
        self.data = {
            k: Q.cast(v)
            for k, v in data.items()
            if Q.cast(v) and (precision is None or k < precision)
        }

    @staticmethod
    def cast(x):
        return x if isinstance(x, Poly) else Poly(x)

    def limit(self, x):
        bounds = [v for v in (self.precision, x.precision) if v is not None]
        return min(bounds) if bounds else None

    def __getitem__(self, k):
        return self.data.get(k, Q())

    def __add__(self, x):
        x = Poly.cast(x)
        return Poly(
            {k: self[k] + x[k] for k in self.data.keys() | x.data.keys()}, self.limit(x)
        )

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.data.items()}, self.precision)

    def __sub__(self, x):
        return self + (-Poly.cast(x))

    def __rsub__(self, x):
        return Poly.cast(x) + (-self)

    def __mul__(self, x):
        x = Poly.cast(x)
        data = {}
        limit = self.limit(x)
        for i, a in self.data.items():
            for j, b in x.data.items():
                if limit is None or i + j < limit:
                    data[i + j] = data.get(i + j, Q()) + a * b
        return Poly(data, limit)

    __rmul__ = __mul__

    def __truediv__(self, x):
        if not isinstance(x, Poly):
            return Poly(
                {k: v / Q.cast(x) for k, v in self.data.items()}, self.precision
            )
        assert x[0] and not any(k < 0 for k in x.data)
        precision = self.limit(x)
        assert precision is not None
        out = {}
        for i in range(precision):
            out[i] = (self[i] - sum(x[k] * out[i - k] for k in range(1, i + 1))) / x[0]
        return Poly(out, precision)

    def __pow__(self, n):
        assert n >= 0
        out = Poly(1)
        base = self
        while n:
            if n & 1:
                out = out * base
            base = base * base
            n //= 2
        return out

    def derivative(self):
        return Poly(
            {k - 1: k * v for k, v in self.data.items() if k},
            None if self.precision is None else self.precision - 1,
        )

    def coeffs(self):
        assert not any(k < 0 for k in self.data)
        return [self[i] for i in range(max(self.data, default=-1) + 1)]

    def __call__(self, x):
        return sum(v * Q.cast(x) ** k for k, v in self.data.items())

    def same(self, x):
        return self.data == Poly.cast(x).data


class Arb:
    def __init__(self, x):
        self.value = F(x)

    def sqrt(self):
        assert self.value == 27
        return Q(0, 1)


def series(p, precision):
    return Poly(p, precision)
