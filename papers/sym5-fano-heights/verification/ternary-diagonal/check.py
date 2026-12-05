"""Exact curve, generic incidence, homogeneous substitution and endpoint algebra."""

from fractions import Fraction
import json
from math import gcd
from pathlib import Path
import sys
import sympy as sp
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor,
)
from incidence import certify
from inputs import DENOMINATOR, expressions

assert sp.__version__ == "1.14.0"
s, z, x, h, a, b = sp.symbols("s z x h a b")
raw_coefficients, raw_points = expressions()
root = [eval(value, {"z": z}) for value in raw_coefficients]
points = [[eval(value, {"s": s}) for value in pair] for pair in raw_points]
# Read the existing Gauss model and its (6h)^2,(6h)^3 short-model scale.
# h^2=(z-5)(z+27), so no square root is needed for these coefficients.
import re

text = DENOMINATOR.read_text()
gauss = []
for label in ("A_g", "B_g"):
    match = re.search(label + r"=(-?)\\frac\{([^{}]+)\}\{([^{}]+)\}", text)
    assert match is not None
    values = [
        parse_expr(
            value,
            local_dict={"z": z},
            transformations=standard_transformations
            + (implicit_multiplication_application, convert_xor),
        )
        for value in match.group(2, 3)
    ]
    gauss.append((-1 if match.group(1) else 1) * values[0] / values[1])
assert r"h^2=(z-5)(z+27)" in text
scale_square = 36 * (z - 5) * (z + 27)
quotient = [
    sp.cancel(gauss[0] * scale_square**2),
    sp.cancel(gauss[1] * scale_square**3),
]
curves = {"R": root, "C": quotient}
j_expected = {"R": (z + 3) ** 3 * (z + 27) / z, "C": (z + 243) ** 3 * (z + 27) / z**3}
curve_records = {}
for name, (A, B) in curves.items():
    delta = -16 * (4 * A**3 + 27 * B**2)
    expected = (
        2**12 * 3**12 * z ** (1 if name == "R" else 3) * (z + 27) ** 2 * (z - 5) ** 6
    )
    assert sp.expand(delta - expected) == 0
    numerator, denominator = sp.fraction(j_expected[name])
    assert sp.expand((-48 * A) ** 3 * denominator - delta * numerator) == 0
    curve_records[name] = {
        "A": str(sp.factor(A)),
        "B": str(sp.factor(B)),
        "short_discriminant": str(sp.factor(delta)),
        "j": str(sp.factor(j_expected[name])),
    }
# Integral short-root good model on the unit Z chart, with Z=1/h.
X = sp.Symbol("X")
d = z - 5
x_old = 9 * X + 3 * d * (z + 27)
good_root = X**3 + d * (z + 27) * X**2 + 8 * d**2 * (z + 27) * X + 16 * d**3 * (z + 27)
assert sp.expand(x_old**3 + root[0] * x_old + root[1] - 27**2 * good_root) == 0
good_delta = 16 * sp.discriminant(good_root, X)
assert sp.expand(good_delta - 2**12 * z * d**6 * (z + 27) ** 2) == 0
# The existing reciprocal twist can also be checked at the coefficient level.
root_reciprocal = [sp.cancel(value.subs(z, 1 / h)) for value in root]
quotient_reciprocal = [sp.cancel(value.subs(z, 729 * h)) for value in quotient]
ratios = [
    sp.cancel(q / r) for q, r in zip(quotient_reciprocal, root_reciprocal, strict=True)
]
twist = sp.factor(sp.cancel(ratios[1] / ratios[0]))
assert sp.cancel(ratios[0] - twist**2) == 0
assert sp.cancel(ratios[1] - twist**3) == 0
assert twist != 0
good_root_record = {
    "unit_variable": "Z=1/h",
    "coordinate_change": "x_old=9X+3(Z-5)(Z+27), y_old=27Y",
    "right_hand_side": str(sp.factor(good_root)),
    "discriminant": str(sp.factor(good_delta)),
    "reciprocal_twist_delta": str(twist),
    "twist_identity": "A_C(729h)=delta^2*A_R(1/h), B_C(729h)=delta^3*B_R(1/h)",
    "scope": "Exact coefficient identities; no assertion of extension on the fine node",
}
for px, py in points:
    assert (
        sp.expand(py**2 - px**3 - root[0].subs(z, s * s) * px - root[1].subs(z, s * s))
        == 0
    )
incidence = certify(root, points)
# Meaningful bivariate substitutions for the two unit marking charts:
# s=a/b and s=27a/b. All coefficients and point equations clear in Z[a,b].
homogeneous = []
for factor in (1, 27):
    parameter = sp.Rational(factor) * a / b
    substituted_z = parameter**2
    for name, (A, B) in curves.items():
        AH = sp.cancel(b**8 * A.subs(z, substituted_z))
        BH = sp.cancel(b**12 * B.subs(z, substituted_z))
        assert sp.Poly(AH, a, b, domain=sp.ZZ) and sp.Poly(BH, a, b, domain=sp.ZZ)
        if name == "R":
            for px, py in points:
                X = sp.cancel(b**4 * px.subs(s, parameter))
                Y = sp.cancel(b**6 * py.subs(s, parameter))
                assert sp.Poly(X, a, b, domain=sp.ZZ) and sp.Poly(Y, a, b, domain=sp.ZZ)
                assert sp.expand(Y**2 - X**3 - AH * X - BH) == 0
        homogeneous.append(
            {
                "marking": "s=a/b" if factor == 1 else "s=27a/b",
                "curve": name,
                "b8_A": str(sp.factor(AH)),
                "b12_B": str(sp.factor(BH)),
                "cleared_denominator_point_identities": name == "R",
            }
        )


def mod3_rational(value, var):
    num, den = sp.fraction(sp.cancel(value))
    nr = sp.Poly(num, var, domain=sp.ZZ).set_modulus(3).as_expr()
    dr = sp.Poly(den, var, domain=sp.ZZ).set_modulus(3).as_expr()
    assert dr != 0
    return sp.cancel(nr / dr)


charts = {}
for label, variable, substitution in [("z_unit", z, z), ("h_unit_z_729h", h, 729 * h)]:
    values = {
        name: sp.cancel(value.subs(z, substitution))
        for name, value in j_expected.items()
    }
    residues = {name: mod3_rational(value, variable) for name, value in values.items()}
    assert residues == (
        {"R": z**3, "C": z} if label == "z_unit" else {"R": 1 / h, "C": 1 / h**3}
    )
    charts[label] = {
        "exact": {k: str(sp.factor(v)) for k, v in values.items()},
        "residues_F3": {k: str(v) for k, v in residues.items()},
    }
    for residue in residues.values():
        assert residue.subs(variable, 1) == 1
rotation = [(i, 0) for i in range(3)]
assert all((yy * yy - xx**3 + xx) % 3 == 0 for xx, yy in rotation)
assert [(xx + 1) % 3 for xx, yy in rotation] == [1, 2, 0]
assert gcd(2, 3) == 1
height = 537477120
twice = 2 * height
reciprocal = Fraction(twice, 243)
assert twice == 1074954240 and reciprocal == 4423680
result = {
    "schema": "ternary-diagonal-local-v1",
    "curves": curve_records,
    "short_root_good_model": good_root_record,
    "base_points_on_R": [[str(sp.factor(v)) for v in point] for point in points],
    "generic_incidence_recipes": incidence,
    "bivariate_substitutions": homogeneous,
    "unit_chart_j": charts,
    "F3_nonzero_two_torsion": rotation,
    "F3_x_plus_one_cycle": [0, 1, 2, 0],
    "normalization_arithmetic": {
        "input": height,
        "twice": twice,
        "divisor": 243,
        "twice_divided": str(reciprocal),
    },
    "scope": "Exact generic incidence and local polynomial identities; unit-chart residues and a bounded F3 rotation, not a trait or specialization theorem",
}
if sys.argv[1:] == ["--finite"]:
    for prime in (23, 47):
        for marking in range(2, 7):
            rr = [int(v.subs(z, marking * marking)) % prime for v in root]
            for point_id, point in enumerate(points):
                xx, yy = [int(v.subs(s, marking)) % prime for v in point]
                for control in (0, 1):
                    residual = (yy * yy - xx**3 - rr[0] * xx - rr[1] - control) % prime
                    print("case", prime, marking, point_id, control, int(residual != 0))
    print("F3 rotation: (0,0) -> (1,0) -> (2,0) -> (0,0); permutation rank=3")
else:
    assert not sys.argv[1:]
    print(json.dumps(result, indent=2, sort_keys=True))
