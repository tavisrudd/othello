"""Rigorous fixed-point period bounds and exact bounded rational search."""

from fractions import Fraction as Q
from math import gcd, isqrt
from pathlib import Path
import json

scale = 10**65
H = 10**6


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def root(x):
    n = isqrt(floor(x * scale**2))
    return Q(n, scale), Q(n + 1, scale)


def cubic(x):
    return x**3 - 3024 * x - 26136


def zero(a, b):
    a, b = a * scale, b * scale
    sign = cubic(Q(a, scale)) > 0
    while b - a > 1:
        mid = (a + b) // 2
        if (cubic(Q(mid, scale)) > 0) == sign:
            a = mid
        else:
            b = mid
    return Q(a, scale), Q(b, scale)


def atan(x):
    s = sum((-1) ** j * x ** (2 * j + 1) / (2 * j + 1) for j in range(61))
    return s - x**123 / 123, s


def agm(bracket):
    # AGM(1,b) is monotone in b; geometric means below, arithmetic above.
    answers = []
    for upper, b in enumerate(bracket):
        a = Q(1)
        for _ in range(9):
            lo, hi = root(a * b)
            a, b = (a + b) / 2, hi if upper else lo
        answers.append(a if upper else b)
    return answers


def decimals(iv, n):
    def fmt(x):
        k, r = divmod(x, 10**n)
        return f"{k}.{r:0{n}d}"

    return [fmt(floor(iv[0] * 10**n)), fmt(ceil(iv[1] * 10**n))]


e3, e2, e1 = [zero(*ab) for ab in [(-60, -48), (-10, 0), (50, 60)]]


def diff(x, y):
    return x[0] - y[1], x[1] - y[0]


def div(x, y):
    assert min(*x, *y) > 0
    return x[0] / y[1], x[1] / y[0]


def sqrt_pair(x):
    return root(x[0])[0], root(x[1])[1]


span = diff(e1, e3)
a, b = atan(Q(1, 5)), atan(Q(1, 239))
pi = (16 * a[0] - 4 * b[1], 16 * a[1] - 4 * b[0])


def period(gap):
    g = agm(sqrt_pair(div(gap, span)))
    return div(div(pi, sqrt_pair(span)), g)


up, um = period(diff(e1, e2)), period(diff(e2, e3))
product = div([up[i] ** 6 * um[i] ** 3 for i in (0, 1)], [(2 * x) ** 3 for x in pi])
omega = [8 * x for x in product]
D = list(
    map(Q, json.loads(Path("archived-derivative.json").read_text())["ordinary_derivatives"]["2"])
)
reg = json.loads(Path("../heights/regulator.json").read_text())
R = [Q(x, 10 ** reg["places"]) for x in reg["R"]]
factor = [2 * x * y for x, y in zip(omega, R)]
q = div(D, factor)
result = {
    k: decimals(v, 40)
    for k, v in dict(
        uplus=up,
        uminus_abs=um,
        elliptic_product=product,
        Omega=omega,
        twice_Omega_R=factor,
        q=q,
        kappa=div(D, [2 * x for x in omega]),
    ).items()
}


# Normalize q=a*b^2 with a squarefree, and denominator tested for primitivity at 7.
def allowed(m, n):
    if n % 7 == 0:
        return False
    value = m * n
    for p in [2, 3, 5]:
        while value % p == 0:
            value //= p
    if value % 29:
        return False
    value //= 29
    return isqrt(value) ** 2 == value


# Scan ordinary fractions by increasing denominator to the first three.
def matching(n):
    return range(ceil(q[0] * n), floor(q[1] * n) + 1)


ordinary = []
for n in range(1, H + 1):
    for m in matching(n):
        if gcd(m, n) == 1:
            ordinary.append(Q(m, n))
    if len(ordinary) >= 3:
        break


# For reduced m/n, split squarefree(m*n) between numerator and denominator.
# Their squarefree parts are coprime. Generate every such denominator, then
# bound the numerator square root using the exact interval.
def shaped():
    rows = set()
    for a in [1, 2, 3, 5, 6, 10, 15, 30]:
        for f in range(1, 29 * a + 1):
            if (29 * a) % f:
                continue
            g = 29 * a // f
            for j in range(1, isqrt(H // g) + 1):
                n = g * j * j
                if n % 7 == 0:
                    continue
                top = isqrt(floor(q[1] * n / f))
                for i in range(isqrt(floor(q[0] * n / f)), top + 1):
                    m = f * i * i
                    if (
                        m > 0
                        and m <= H
                        and gcd(m, n) == 1
                        and q[0] * n <= m <= q[1] * n
                    ):
                        assert allowed(m, n)
                        rows.add(Q(m, n))
    return sorted(rows, key=lambda r: (r.denominator, r.numerator))


shape = shaped()


def row(x):
    return [str(x), decimals([v * x for v in factor], 12)]


result["ordinary_first"] = [row(x) for x in ordinary[:3]]
result["shape_first"] = [row(x) for x in shape[:3]]
result["shape_count"] = len(shape)
result["seed_monomial_q"] = decimals([8 * x for x in q], 30)
result["normalized_29_cube"] = decimals([29**3 * x for x in q], 12)
target = Q(405, 29**3)
assert target in shape
neighbor = min((x for x in shape if x != target), key=lambda x: abs(x - target))
result["nearest_to_405"] = row(neighbor)
result["Lpp_separation_from_405"] = decimals(
    [v * abs(target - neighbor) for v in factor], 12
)
result["all_shape_candidates"] = [str(x) for x in shape]
by_value = sorted(shape)
if len(shape) >= 2:
    gaps = [y - x for x, y in zip(by_value, by_value[1:])]
    result["minimum_Lpp_gap_in_shape_search"] = decimals(
        [x * min(gaps) for x in factor], 12
    )
result["farey_width_suffices_Lpp"] = decimals([x / H**2 for x in factor], 12)
print(json.dumps(result, indent=2))
