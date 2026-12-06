"""Exact contour geometry and derivative conventions, without numerical transport."""

from fractions import Fraction as F
from math import comb, isqrt, ceil
from pathlib import Path
import json

D = 1000000
routes = [
    ("u_rect", [(F(7), 0), (F(7), 3), (F(3, 2), 3), (F(3, 2), 0)], False),
    ("u_diag", [(F(7), 0), (F(4), 4), (F(3, 2), 0)], False),
]
for label, end in [("A", F(2, 3)), ("B", F(1, 18))]:
    for height, den in [(F(1, 12), 12), (F(1, 8), 8)]:
        routes.append(
            (
                f"s_{label}{den}",
                [(F(1, 7), 0), (F(1, 7), height), (end, height), (end, 0)],
                True,
            )
        )


def brackets(s):
    out = [] if s else [(0, 0)]
    for n, d in [(1, 5), (1, 27), (5, 729)] if s else [(5, 1), (27, 1), (729, 5)]:
        k = isqrt(n * D * D // d)
        assert k * k * d <= n * D * D < (k + 1) ** 2 * d
        out += [(k, k + 1), (-k - 1, -k)]
    return out


def distance(point, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    length = dx * dx + dy * dy
    dot = (point[0] - a[0]) * dx + (point[1] - a[1]) * dy
    t = max(F(0), min(F(1), dot / length))
    return (a[0] + t * dx - point[0]) ** 2 + (a[1] + t * dy - point[1]) ** 2


def clearance(a, b, interval):
    lo, hi = [F(x, D) for x in interval]
    values = [distance((x, 0), a, b) for x in [lo, hi]]
    for x, y in [a, b]:
        values.append(y * y + (max(lo - x, F(0), x - hi)) ** 2)
    assert a[1] >= 0 and b[1] >= 0 and (a[1] > 0 or b[1] > 0)
    return min(values)


lines = []
report = {}
for name, vertices, s in routes:
    lower = []
    for index, (a, b) in enumerate(zip(vertices, vertices[1:])):
        bound = min(clearance(a, b, p) for p in brackets(s))
        assert bound > F(1, 10000)
        dx, dy = [int((b[j] - a[j]) * 504) for j in range(2)]
        assert dx % 29 or dy % 29
        lines += [
            f"segment,{name},{index},clearance_gt=1/100,tangent_rank29=1",
            f"control,{int(s)},{index},0,1",
        ]
        lower.append(str(bound))
    lines.append(f"route,{name},segments={len(vertices)-1}")
    data = {
        "vertices": [[str(x), str(y)] for x, y in vertices],
        "segment_clearance_squared_lower": lower,
    }
    if s:
        steps = sum(
            ceil((abs(b[0] - a[0]) + abs(b[1] - a[1])) / F(1, 400))
            for a, b in zip(vertices, vertices[1:])
        )
        data["axis_segment_count_at_max_step_1_over_400"] = steps
        assert F(4, 400) <= F(1, 100)
    report[name] = data
for kind, s in [("u", False), ("s", True)]:
    for index, (a, b) in enumerate(brackets(s)):
        lines.append(f"pole,{kind},{index},{a},{b}")
assert len(brackets(False)) == 7 and sum(0 < a < b < D for a, b in brackets(True)) == 3
lines += [
    "control,0,99,7,0",
    "control,1,99,3,0",
    "reciprocal,uA=3/2,uB=18,XA=9/4,XB=324,det3_sym5_cup=243",
]
assert "\n".join(lines) + "\n" == Path("route-native.txt").read_text()
u = F(3, 2)
v = 27 / u
assert v == 18 and u * u == F(9, 4) and v * v == 324
z = lambda u: (5 * u * u - 729) / (u * u - 5)
assert z(v) == 729 / z(u) and 1 / u == F(2, 3) and 1 / v == F(1, 18)
# Exact values of the X->u chain rule and s=1/u plus period gauge.
SCALE = 1000
for s in [F(1, 7), F(2, 3), F(1, 18), F(1, 2), F(1, 10)]:
    u = 1 / s
    X = u * u
    T = X - 5
    L = 5 * X - 729
    M = L + 27 * T
    den = T * L * M
    ax = -F(1, 12) * (L * M + 15 * T * M + 64 * T * L)
    bx = F(SCALE**2, 36)
    cx = -F(27 * 704**2, 108 * SCALE**2) * M * (L + 243 * T)
    au = -u * F(1, 6) * (L * M + 15 * T * M + 64 * T * L)
    bu = F(SCALE**2, 18) * u
    cu = -F(27 * 704**2, 3 * SCALE**4) * M * (L + 243 * T) * bu
    assert (au, bu, cu) == (2 * u * ax, 2 * u * bx, 2 * u * cx)
    Ts, Ls = 1 - 5 * s * s, 5 - 729 * s * s
    Ms = Ls + 27 * Ts
    ds = Ts * Ls * Ms
    ats = -F(1, 12) * (
        (-10 * s) * Ls * Ms + 3 * (-1458 * s) * Ts * Ms + 2 * (-1728 * s) * Ts * Ls
    )
    bs = -F(SCALE**2, 18) * s
    cs = -F(27 * 704**2, 3 * SCALE**4) * Ms * (Ls + 243 * Ts) * bs
    assert ats / ds == -1 / s - au / (s * s * den)
    assert bs / ds == -bu / (s**4 * den) and cs / ds == -cu / den
assert (1 * 5 * (5 + 27)) == 160  # regular-system denominator at s=0


# Exact coefficient check of the cleared s-connection diagonal identity.
def p_add(*terms):
    out = [F(0)] * max(len(poly) for _, poly in terms)
    for factor, poly in terms:
        for j, value in enumerate(poly):
            out[j] += factor * value
    while out and out[-1] == 0:
        out.pop()
    return out


def p_mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


Ts, Ls, Ms = [1, 0, -5], [5, 0, -729], [32, 0, -864]
Ds = p_mul(p_mul(Ts, Ls), Ms)
left = p_mul(
    [0, -1],
    p_add(
        (1, p_mul(p_mul([0, -10], Ls), Ms)),
        (3, p_mul(p_mul([0, -1458], Ts), Ms)),
        (2, p_mul(p_mul([0, -1728], Ts), Ls)),
    ),
)
right = p_add((-12, Ds), (2, p_mul(Ls, Ms)), (30, p_mul(Ts, Ms)), (128, p_mul(Ts, Ls)))
assert p_add((1, left), (-1, right)) == []
# Reproduce the printed sym_five convention and its weighted alternating cup.
M = [[0, 3], [-1, -3]]
R = []
for k in range(6):
    row = [0] * 6
    for i in range(6 - k):
        for j in range(k + 1):
            row[i + j] += (
                comb(5 - k, i)
                * comb(k, j)
                * M[0][0] ** (5 - k - i)
                * M[1][0] ** i
                * M[0][1] ** (k - j)
                * M[1][1] ** j
            )
    R.append(row)
for i in range(6):
    for j in range(6):
        actual = sum((-1) ** k * comb(5, k) * R[k][i] * R[5 - k][j] for k in range(6))
        expected = 243 * ((-1) ** i * comb(5, i) if j == 5 - i else 0)
        assert actual == expected
report["conventions"] = {
    "u_derivative": "d/d u =2u d/dX",
    "s_derivative": "du/ds=-1/s^2 with period gauge diag(1/s,s)",
    "checked_samples": 5,
    "s_zero_denominator": 160,
    "sym5_cup_factor": 243,
    "dual_normalized_cup_factor": "1/243",
    "s_diagonal_cleared_coefficient_identity": True,
    "scope": "Exact sample identities plus geometric clearance; no ODE solution or height value",
}
report["step_count_arithmetic"] = {
    "seed_record_cusp": 138,
    "seed_record_infinity": 122,
    "seed_record_reciprocal": 109,
    "additional_A12_B12": report["s_A12"]["axis_segment_count_at_max_step_1_over_400"]
    + report["s_B12"]["axis_segment_count_at_max_step_1_over_400"],
    "additional_A8_B8": report["s_A8"]["axis_segment_count_at_max_step_1_over_400"]
    + report["s_B8"]["axis_segment_count_at_max_step_1_over_400"],
}
print(json.dumps(report, indent=2, sort_keys=True))
