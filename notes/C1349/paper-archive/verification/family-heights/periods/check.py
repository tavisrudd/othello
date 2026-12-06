"""Exact replay of the native model/root-bracket arithmetic, without period evaluation."""

from fractions import Fraction as F
from pathlib import Path

A, B = -3024, -26136
f = lambda x: x**3 + A * x + B
delta = -16 * (4 * A**3 + 27 * B**2)
c4, c6 = -48 * A, -864 * B
assert delta == 1474709566464 and c4**3 - c6**2 == 1728 * delta
lines = []
leftover = delta


def valuation(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


for p in [2, 3, 29]:
    v = valuation(delta, p)
    leftover //= p**v
    lines.append(f"bad_prime,{p},vDelta={v},vc4={valuation(c4,p)}")
assert leftover == 1 and delta > 0
lines.append(f"model,A={A},B={B},Delta={delta},c4={c4},c6={c6},real_components=2")
for index, (lo, hi) in enumerate([(-60, -48), (-10, 0), (50, 60)]):
    assert f(lo) * f(hi) < 0
    derivative_sign = -1 if index == 1 else 1
    assert ((3 * lo**2 + A) > 0) == (derivative_sign > 0) and (
        (3 * hi**2 + A) > 0
    ) == (derivative_sign > 0)
    lines.append(f"root,{index},{lo},{hi},{f(lo)},{f(hi)}")
# Three disjoint brackets contain all roots of the degree-three polynomial.
assert F(38, 120) == F(19, 60) and F(60, 98) == F(30, 49)
assert 1 - F(30, 49) == F(19, 49) and 1 - F(19, 60) == F(41, 60)
lines.append(
    "root_model,e3=(-60:-48),e2=(-10:0),e1=(50:60),span_square=(98:120),m_bounds=(19/60:30/49),complementary_m_bounds=(19/49:41/60)"
)
for p in [2, 3, 5, 7, 11, 29]:
    lines.append(f"finite,{p},discriminant_zero={int(delta%p==0)}")
for split, samples in [
    (0, [(0, -60), (1, -48), (2, -10), (3, 0)]),
    (1, [(4, 50), (5, 60), (6, 1), (7, -1)]),
]:
    for index, x in samples:
        residual = f(x)
        sign = (residual > 0) - (residual < 0)
        lines.append(f"control,{split},{index},{sign},{int(residual>0)}")
assert "\n".join(lines) + "\n" == Path("native.txt").read_text()
print(
    "PASS: exact discriminant/support, ordered primitive-period root model and finite sign controls; no periods evaluated"
)
