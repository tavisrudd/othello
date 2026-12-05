"""Check the binary discriminants, coordinate identities, norms and Jacobian ranks."""

from fractions import Fraction as F
from itertools import permutations
from math import prod
from pathlib import Path
import json, subprocess

REV = "36fd39db5374ee1964a9fb2254f9b3b8263d18b5"
geometry = "papers/sym5-fano-heights/verification/geometry/eleven_singular.py"
ns = {"__name__": "source", "__file__": str(Path(__file__).resolve())}
exec(
    compile(
        subprocess.check_output(["git", "cat-file", "blob", REV + ":" + geometry]),
        "<pinned geometry>",
        "exec",
    ),
    ns,
)
ns["P"] = 5
_, quadrics = ns["matrices"]()
cubic = {}
for j, q in enumerate(quadrics):
    for e, c in q.items():
        ee = list(e)
        ee[j] += 1
        ee = tuple(ee)
        cubic[ee] = (cubic.get(ee, 0) + c * 2) % 5
units = [tuple(int(i == j) for i in range(5)) for j in range(5)]
coords = [{e: 1} for e in units] + [{e: 4 for e in units}]
p3 = {}
for x in coords:
    for e, c in ns["multiply"](ns["multiply"](x, x), x).items():
        p3[e] = (p3.get(e, 0) + c) % 5
g = {e: (p3.get(e, 0) - cubic.get(e, 0)) % 5 for e in set(p3) | set(cubic)}


def rank(a):
    a = [row[:] for row in a]
    k = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(k, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[k], a[pivot] = a[pivot], a[k]
        inverse = pow(a[k][j], -1, 5)
        a[k] = [v * inverse % 5 for v in a[k]]
        for i in range(k + 1, len(a)):
            f = a[i][j]
            if f:
                a[i] = [(x - f * y) % 5 for x, y in zip(a[i], a[k])]
        k += 1
        if k == len(a):
            break
    return k


lines = []
columns = list(ns["monomials"](6))
indices = {e: i for i, e in enumerate(columns)}
for name, mark in [("s+", 1), ("s-", -1), ("r+", 2), ("r-", -2)]:
    expected_square = 1 if name.startswith("s") else 4
    assert mark * mark % 5 == expected_square and 2 * mark % 5 != 0
    poly = {
        e: ((mark - 1) * p3.get(e, 0) + 6 * g.get(e, 0)) % 5 for e in set(p3) | set(g)
    }
    rows = []
    for j in range(5):
        for mon in ns["monomials"](4):
            row = [0] * 210
            for e, c in poly.items():
                if e[j]:
                    exponent = [e[k] + mon[k] for k in range(5)]
                    exponent[j] -= 1
                    row[indices[tuple(exponent)]] = c * e[j] % 5
            rows.append(row)
    assert rank(rows) == 210
    lines += [f"case,{name},0,210,1", f"case,{name},1,0,0"]
lines.append(
    "p5,homogeneous_markings=1:4:2:3,all_four_rank=210,includes_infinity_chart=1"
)


def scalar(x):
    return (F(x), F(0))


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def mul(x, y):
    return (x[0] * y[0] + 29 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def scale(x, n):
    return mul(x, scalar(n))


def power(x, n):
    result = scalar(1)
    for _ in range(n):
        result = mul(result, x)
    return result


def disc(f):
    a, b, c, d = f
    terms = [
        scale(mul(mul(a, b), mul(c, d)), 18),
        scale(mul(power(b, 3), d), -4),
        mul(power(b, 2), power(c, 2)),
        scale(mul(a, power(c, 3)), -4),
        scale(mul(power(a, 2), power(d, 2)), -27),
    ]
    result = scalar(0)
    for term in terms:
        result = add(result, term)
    return result


def factors(n):
    n = abs(n)
    assert n != 0
    result = {}
    for p in [2, 3, 29]:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            result[str(p)] = e
    assert n == 1, ("extra prime cofactor", n)
    return result


report = {}
for name, s in [("s", (F(0), F(3))), ("r", (F(0), F(9, 29)))]:
    f = [
        scalar(2),
        add(scalar(3), scale(s, -1)),
        add(scalar(-3), scale(s, -1)),
        scalar(-2),
    ]
    forms = [
        [add(s, scalar(-1)), scalar(-2)],
        [scalar(2), add(s, scalar(1))],
        [add(scale(s, -1), scalar(-1)), add(scalar(1), scale(s, -1))],
    ]
    product = [scalar(1)]
    for form in forms:
        out = [scalar(0)] * (len(product) + 1)
        for j, x in enumerate(product):
            for k, y in enumerate(form):
                out[j + k] = add(out[j + k], mul(x, y))
        product = out
    combined = [add(scale(x, 4), y) for x, y in zip(f, product)]
    values = [("discF", disc(f)), ("discK", disc(combined))]
    for label, (a, b) in zip(["resX", "resY", "resW"], forms):
        value = scalar(0)
        for j, c in enumerate(f):
            value = add(value, mul(c, mul(power(scale(b, -1), 3 - j), power(a, j))))
        values.append((label, value))
    report[name] = {}
    for label, value in values:
        norm = value[0] ** 2 - 29 * value[1] ** 2
        assert norm
        lines.append(f"norm,{name},{label},{norm.numerator},{norm.denominator}")
        report[name][label] = {
            "norm": str(norm),
            "numerator_factors": factors(norm.numerator),
            "denominator_factors": factors(norm.denominator),
        }


def red(x):
    x = F(x)
    assert x.denominator % 5
    return x.numerator * pow(x.denominator, -1, 5) % 5


u, z, w, c = F(3, 2), F(261), F(81, 29), F(1, 58)
delta = -16 * (4 * (-3024) ** 3 + 27 * (-26136) ** 2)
assert tuple(red(x) for x in [u, z, w, c, delta]) == (4, 1, 4, 2, 4)
for t in [z, w]:
    assert red(t * (t - 5) * (t + 27))
for x in [u * u - 5, 5 * u * u - 729, u * u - 27]:
    assert red(x)
coordinate = [
    [1, 0, 1, 0, 0],
    [1, 0, -1, 0, 0],
    [0, 1, 0, 1, 0],
    [-1, -1, 0, 0, 1],
    [-1, -1, 0, 0, -1],
]
det = sum(
    (-1) ** sum(p[i] > p[j] for i in range(5) for j in range(i + 1, 5))
    * prod(coordinate[i][p[i]] for i in range(5))
    for p in permutations(range(5))
)
assert det == -4
lines.append(
    "charts5,u=4,z=1,w=4,c=2,Delta_min=4,all_cusp_and_parameter_factors_units=1,coordinate_det_mod5=1"
)
assert "\n".join(lines) + "\n" == Path("support-native.txt").read_text()


# Universal coefficient identities over Z[s], independent of specialized norms.
class Polynomial:
    def __init__(self, *coefficients):
        values = list(coefficients)
        while values and values[-1] == 0:
            values.pop()
        self.coefficients = tuple(values)

    @staticmethod
    def cast(value):
        return value if isinstance(value, Polynomial) else Polynomial(value)

    def __add__(self, other):
        other = self.cast(other)
        a = self.coefficients
        b = other.coefficients
        return Polynomial(
            *(
                (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
                for i in range(max(len(a), len(b)))
            )
        )

    __radd__ = __add__

    def __neg__(self):
        return Polynomial(*(-x for x in self.coefficients))

    def __sub__(self, other):
        return self + -self.cast(other)

    def __rsub__(self, other):
        return self.cast(other) + -self

    def __mul__(self, other):
        other = self.cast(other)
        out = [0] * (len(self.coefficients) + len(other.coefficients))
        for i, a in enumerate(self.coefficients):
            for j, b in enumerate(other.coefficients):
                out[i + j] += a * b
        return Polynomial(*out)

    __rmul__ = __mul__

    def __pow__(self, n):
        value = Polynomial(1)
        for _ in range(n):
            value = value * self
        return value

    def __eq__(self, other):
        return self.coefficients == self.cast(other).coefficients


S = Polynomial(0, 1)
F0 = list(map(Polynomial.cast, [2, 3 - S, -3 - S, -2]))
minus = list(map(Polynomial.cast, [2, 3 + S, -3 + S, -2]))
linear = [[S - 1, Polynomial(-2)], [Polynomial(2), S + 1], [-S - 1, 1 - S]]
prod0 = [Polynomial(1)]
for form in linear:
    out = [Polynomial(0)] * (len(prod0) + 1)
    for j, x in enumerate(prod0):
        for k, y in enumerate(form):
            out[j + k] = out[j + k] + x * y
    prod0 = out
K = [4 * x + y for x, y in zip(F0, prod0)]
assert K == [(5 - S**2) * x for x in minus]
a0, b0, c0, d0 = F0
D = (
    18 * a0 * b0 * c0 * d0
    - 4 * b0**3 * d0
    + b0**2 * c0**2
    - 4 * a0 * c0**3
    - 27 * a0**2 * d0**2
)
assert D == (S**2 + 27) ** 2
universal_resultants = []
for alpha, beta in linear:
    value = sum(
        coefficient * (-beta) ** (3 - j) * alpha**j for j, coefficient in enumerate(F0)
    )
    assert value == -4 * S * (S**2 - 5)
    universal_resultants.append(list(value.coefficients))
report["universal_coefficient_identities"] = {
    "K_s": "(5-s^2)F_-s",
    "discF_coefficients": list(D.coefficients),
    "linear_resultant_coefficients": universal_resultants,
    "ring": "Z[s]",
}

# Verify the exact source coordinate identities, before using the supplied forms.
import itertools as it

zero = (0, 0, 0, 0, 0)
linear = [{tuple(int(i == j) for i in range(5)): 1} for j in range(5)]


def psum(*items):
    out = {}
    for poly, scale_ in items:
        for e, c_ in poly.items():
            out[e] = out.get(e, 0) + scale_ * c_
    return {e: c_ for e, c_ in out.items() if c_}


def pmul(a_, b_):
    out = {}
    for e, c_ in a_.items():
        for f, d_ in b_.items():
            exponent = tuple(x + y for x, y in zip(e, f))
            out[exponent] = out.get(exponent, 0) + c_ * d_
    return {e: c_ for e, c_ in out.items() if c_}


def ppow(a_, n):
    out = {zero: 1}
    for _ in range(n):
        out = pmul(out, a_)
    return out


a_, b_, x_, y_, w_ = linear
coord = {
    5: psum((a_, 1), (x_, 1)),
    0: psum((a_, 1), (x_, -1)),
    1: psum((b_, 1), (y_, 1)),
    4: psum((b_, 1), (y_, -1)),
    2: psum((a_, -1), (b_, -1), (w_, 1)),
    3: psum((a_, -1), (b_, -1), (w_, -1)),
}


def act(a_, b_, c_, d_, x_):
    if x_ == 5:
        return 5 if c_ == 0 else a_ * pow(c_, -1, 5) % 5
    den = (c_ * x_ + d_) % 5
    return 5 if den == 0 else (a_ * x_ + b_) * pow(den, -1, 5) % 5


triples = {
    tuple(sorted(act(a_, b_, c_, d_, x_) for x_ in [5, 0, 1]))
    for a_, b_, c_, d_ in it.product(range(5), repeat=4)
    if (a_ * d_ - b_ * c_) % 5 == 1
}
exact_p3 = psum(*[(ppow(c_, 3), 1) for c_ in coord.values()])
exact_g3 = psum(
    *[(pmul(pmul(coord[i_], coord[j_]), coord[k_]), 1) for i_, j_, k_ in triples]
)
Qprime = psum(
    (pmul(pmul(a_, b_), psum((a_, 1), (b_, 1))), -1),
    (pmul(a_, ppow(x_, 2)), 1),
    (pmul(b_, ppow(y_, 2)), 1),
    (pmul(psum((a_, 1), (b_, 1)), ppow(w_, 2)), -1),
)
P = psum(
    (ppow(a_, 3), 1),
    (pmul(ppow(a_, 2), b_), 1),
    (pmul(a_, ppow(b_, 2)), -2),
    (ppow(b_, 3), -1),
    (pmul(b_, ppow(x_, 2)), -1),
    (pmul(psum((a_, 1), (b_, 1)), ppow(y_, 2)), 1),
    (pmul(pmul(x_, y_), w_), 2),
    (pmul(a_, ppow(w_, 2)), -1),
)
assert exact_p3 == psum((Qprime, 6)) and exact_g3 == psum((P, 2))
report.update(
    {
        "arithmetic_candidate_primes": [2, 3, 29],
        "p5_jacobian_ranks": [210] * 4,
        "p5_marking_chart": "homogeneous; s+=1 is pole of affine t",
        "coordinate_det": det,
        "cubic_scalar_factor": 6,
        "scope": "Binary discriminants and resultants over Z[s], quadratic norms and the four F5 Jacobian ranks",
    }
)
print(json.dumps(report, indent=2, sort_keys=True))
