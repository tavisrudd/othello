"""Verify the finite coefficients and controls over the rationals."""

from fractions import Fraction
import json
from pathlib import Path

inputs = json.loads(Path("inputs.json").read_text())
c, n = inputs["C"], inputs["N"]
width = inputs["ternary_node_width"]
degree = inputs["isogeny_degree"] ** inputs["power_dimension"]
routing = {
    int(prime): (int(direct), int(reciprocal))
    for label, prime, direct, reciprocal in (
        line.split(",")
        for line in Path("../height-routing/native.txt").read_text().splitlines()
        if line.startswith("valuation,")
    )
}


def dyadic(v):
    if v < inputs["dyadic_min_v_t_plus_27"]:
        raise ValueError("outside the closed dyadic disk")
    return inputs["dyadic_raw_order"]


def raw(v):
    return Fraction(inputs["ternary_endpoint_multiplier"] * c * v, width)


def ternary(v, divisor):
    if not 0 < v < width:
        raise ValueError("outside the ternary node")
    if divisor != degree:
        raise ValueError("wrong reciprocal norm degree")
    return raw(v) / divisor


vz, vw = routing[3]
assert (routing[2], routing[3]) == ((5, 5), (2, 4))
assert tuple(map(dyadic, routing[2])) == (0, 0)
a, b = raw(vz), ternary(vw, degree)
assert (a, b) == (358318080, 2949120)
ha, hb = a / (2 * n), b / (2 * n)
assert (ha, hb) == (46656, 384) and degree * vz * hb == vw * ha
lines = [
    "orders,2,0,0",
    f"orders,3,{a},{b}",
    "coefficients,2,0,0",
    f"coefficients,3,{ha},{hb}",
]


def valuation(value, prime):
    assert value
    count = 0
    while value % prime == 0:
        value //= prime
        count += 1
    return count


A, B = inputs["model_A"], inputs["model_B"]
delta = -16 * (4 * A**3 + 27 * B**2)
va, v4b, vd = valuation(A, 2), valuation(4 * B, 2), valuation(delta, 3)
weighted = va - Fraction(4, 6) * v4b
assert (va, v4b, weighted, vd) == (4, 5, Fraction(2, 3), 10)
shifted = [valuation(k, 3) for k in (B - 3*A - 27, A + 27, -9, 1)]
root_order = Fraction(shifted[0], 3)
assert all(shifted[i] > (3-i)*root_order for i in (1, 2))
assert root_order == Fraction(4, 3) < Fraction(vd, 6) == Fraction(5, 3)
residues = [r for r in range(degree) if (6 * (r + raw(vw)) / degree).denominator == 1]
assert residues == [0, 81, 162]
lines += [
    f"model_valuations,v2A={va},v2_4B={v4b},weighted={weighted},v3Delta={vd}",
    f"normalizations,direct_at_w={raw(vw)},degree={degree},height_divisor={2*n}",
    f"ternary_abscissa,shifted_orders={shifted},root_thirds={3*root_order},distance_sixths={vd}",
    f"ordinary_three,norm_scalar_mod_243={residues}",
]
for v in range(8):
    for divisor in [1, degree]:
        candidate = raw(v) / divisor
        domain = 0 < v < width
        normalization = candidate * degree == raw(v)
        accept = domain and normalization
        try:
            actual = ternary(v, divisor)
        except ValueError:
            assert not accept
        else:
            assert accept and actual == candidate
        lines.append(
            f"case,{v},{divisor},{int(domain)},{int(normalization)},{int(accept)},{candidate}"
        )
for v in range(8):
    try:
        value = dyadic(v)
    except ValueError:
        assert v < 4
        value = -1
    lines.append(f"dyadic,{v},{int(v>=4)},{value}")
assert ternary(3, degree) == Fraction(c, degree) != c
lines.append(f"midpoint,3,raw={c},BB={ternary(3, degree)},wrong_missing_243={c}")
assert "\n".join(lines) + "\n" == Path("native.txt").read_text()
print("PASS: four family orders and coefficients; good-model valuations and scalar residues; domain, norm-degree and midpoint controls")
