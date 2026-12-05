"""Exact dyadic coordinate identities and bounded local leading data."""

import ast
from fractions import Fraction
import json
from pathlib import Path
import runpy
import sys
import sympy as sp

assert sp.__version__ == "1.14.0"
ROOT = Path(__file__).resolve().parent
s, z, x, U, a, b, h, T, X, Y, t, pi = sp.symbols("s z x U a b h T X Y t pi")
# Reuse the sibling input extractor; do not rerun its unrelated incidence checks.
read = runpy.run_path(str(ROOT.parent / "ternary-diagonal/inputs.py"))["expressions"]
root_formulas, point_formulas = read()
root = [eval(value, {"z": z}) for value in root_formulas]
points = [[eval(value, {"s": s}) for value in point] for point in point_formulas]
source = ast.parse((ROOT.parent / "dyadic-mixed/identities.py").read_text())
body = next(
    node
    for node in source.body
    if isinstance(node, ast.FunctionDef) and node.name == "torsion_check"
).body
shared = {"z": z, "d": z - 5}
for name in ("A", "B", "x3"):
    node = next(
        node
        for node in body
        if isinstance(node, ast.Assign)
        and any(
            isinstance(target, ast.Name) and target.id == name
            for target in node.targets
        )
    )
    exec(
        compile(
            ast.Module(body=[node], type_ignores=[]),
            "<shared dyadic polynomial>",
            "exec",
        ),
        shared,
    )
curves = {"R": root, "C": [shared["A"], shared["B"]]}
dual = shared["x3"]
raw_a = (z + 27) * (z + 8 * s + 3) - 128 * s
raw_b = 128 + (z + 27) * (z - 5)
assert sp.expand(points[0][1] / (-108) - raw_a.subs(z, s * s)) == 0
assert sp.expand(points[1][1] / 108 - raw_b.subs(z, s * s)) == 0
records = {}
for name, (AA, BB) in curves.items():
    delta = sp.factor(-16 * (4 * AA**3 + 27 * BB**2))
    expected = (
        2**12 * 3**12 * z ** (1 if name == "R" else 3) * (z + 27) ** 2 * (z - 5) ** 6
    )
    assert sp.expand(delta - expected) == 0
    aa, bb = AA / U**2, BB / U**3
    for error in (
        -16 * (4 * aa**3 + 27 * bb**2) - 1,
        (1 + 64 * aa**3) / (-27) - 16 * bb**2,
    ):
        numerator, denominator = sp.fraction(sp.together(error))
        assert denominator != 0 and sp.rem(numerator, U**6 - delta, U) == 0
    records[name] = {
        "A": str(sp.factor(AA)),
        "B": str(sp.factor(BB)),
        "Delta": str(delta),
        "normalization_relation": "U^6=Delta, a=A/U^2, b=B/U^3",
        "normalized_discriminant": "1",
        "normalized_identity": "(1+64a^3)/(-27)=16b^2",
    }
# Translation and torsion parameter: check the full equations before specialization.
translated = (Y + h / 2) ** 2 - X**3 - a * X - b
assert sp.expand(translated.subs(b, h * h / 4) - (Y * Y + h * Y - X**3 - a * X)) == 0
curve = Y * Y + h * Y - X**3 - a * X
substituted = sp.cancel((-8 / h**3) * curve.subs({X: h * T / 2, Y: -h / 2}))
proposed = T**3 + 4 * a * T / h**2 + 2 / h
assert sp.cancel(substituted - proposed) == 0
assert sp.Poly(proposed, T).degree() == 3 and sp.Poly(proposed, T).LC() == 1
wrong_sign = sp.cancel((8 / h**3) * curve.subs({X: -h * T / 2, Y: -h / 2}))
assert sp.cancel(wrong_sign - (T**3 + 4 * a * T / h**2 - 2 / h)) == 0
assert sp.cancel(proposed - wrong_sign) == 4 / h
# Normalized abscissa of the actual dual three-line on C.
AA, BB = curves["C"]
psi = 3 * x**4 + 6 * AA * x * x + 12 * BB * x - AA * AA
complement, remainder = sp.div(psi, 3 * (x - dual), x)
assert (
    remainder == 0
    and sp.Poly(complement, x).degree() == 3
    and sp.Poly(complement, x).LC() == 1
)
ordinate_squared = sp.factor((x**3 + AA * x + BB).subs(x, dual))
assert ordinate_squared != 0
normalized_psi = (
    3 * X**4 + 6 * (AA / U**2) * X**2 + 12 * (BB / U**3) * X - (AA / U**2) ** 2
)
assert sp.cancel(normalized_psi.subs(X, dual / U)) == 0


def leading(expression):
    poly = sp.Poly(sp.expand(expression), t)
    terms = [
        (monomial[0], coefficient)
        for monomial, coefficient in poly.terms()
        if coefficient
    ]
    order, coefficient = min(terms)
    return {
        "degree": poly.degree(),
        "order": order,
        "leading": str(sp.factor(coefficient)),
    }


# This sixth power is independent of the chosen sixth root U. Cancel the
# raw discriminant before either anchor specialization, which is 0/0
# in the un-cancelled raw-coordinate expression.
delta_c = -16 * (4 * curves["C"][0] ** 3 + 27 * curves["C"][1] ** 2)
base_T = (z + 27) / 16
sixth_power = sp.cancel(dual**6 / delta_c)
assert sp.cancel(sixth_power - 16 * base_T**4 / z**3) == 0
sixth_anchor_data = []
for label, value, degree in [("chordal", 5, 2), ("type_II", -27, 6)]:
    pulled = sp.cancel(sixth_power.subs(z, value + t**degree))
    numerator, denominator = sp.fraction(pulled)
    top, bottom = leading(numerator), leading(denominator)
    order = top["order"] - bottom["order"]
    coefficient = sp.cancel(sp.sympify(top["leading"]) / sp.sympify(bottom["leading"]))
    expected_order = 0 if label == "chordal" else 24
    expected_coefficient = (
        sp.Rational(256, 125) if label == "chordal" else -sp.Rational(1, 2**12 * 3**9)
    )
    assert order == expected_order and coefficient == expected_coefficient
    sixth_anchor_data.append(
        {
            "chart": label,
            "cover_degree": degree,
            "cancelled_pullback": str(sp.factor(pulled)),
            "value_at_anchor": str(sixth_power.subs(z, value)),
            "order": order,
            "leading": str(coefficient),
        }
    )

anchors = []
for label, zvalue, cover_degree in [("chordal", 5, 2), ("type_II", -27, 6)]:
    substituted_z = zvalue + t**cover_degree
    item = {
        "chart": label,
        "substitution": f"z={zvalue}+t^{cover_degree}",
        "cover_degree": cover_degree,
        "curves": {},
    }
    for name, (AA, BB) in curves.items():
        delta = -16 * (4 * AA**3 + 27 * BB**2)
        data = {
            key: leading(value.subs(z, substituted_z))
            for key, value in [("A", AA), ("B", BB), ("Delta", delta)]
        }
        u_order = Fraction(data["Delta"]["order"], 6)
        assert u_order == 2
        data["U_order"] = str(u_order)
        data["normalized_a_order"] = str(Fraction(data["A"]["order"]) - 2 * u_order)
        data["normalized_b_order"] = str(Fraction(data["B"]["order"]) - 3 * u_order)
        if name == "C":
            data["dual_x"] = leading(dual.subs(z, substituted_z))
            data["normalized_dual_x_order"] = str(
                Fraction(data["dual_x"]["order"]) - u_order
            )
        item["curves"][name] = data
    anchors.append(item)


def v2(value):
    value = Fraction(value)
    assert value

    def order(n):
        n = abs(n)
        answer = 0
        while n % 2 == 0:
            answer += 1
            n //= 2
        return answer

    return order(value.numerator) - order(value.denominator)


def rational(value):
    return Fraction(int(sp.numer(value)), int(sp.denom(value)))


ordinary = []
for value in (sp.Rational(-11), sp.Rational(-729, 11)):
    entry = {
        "z": str(value),
        "z_plus_27": str(value + 27),
        "v2_z_plus_27": v2(rational(value + 27)),
        "curves": {},
    }
    assert entry["v2_z_plus_27"] == 4
    for name, (AA, BB) in curves.items():
        av, bv = [rational(sp.cancel(q.subs(z, value))) for q in (AA, BB)]
        delta = -16 * (4 * av**3 + 27 * bv**2)
        vu = Fraction(v2(delta), 6)
        va = Fraction(v2(av)) - 2 * vu
        vb = Fraction(v2(bv)) - 3 * vu
        vh = (2 + vb) / 2
        assert (v2(av), v2(bv), v2(delta), vu, va, vb, vh) == (
            15,
            20,
            44,
            Fraction(22, 3),
            Fraction(1, 3),
            -2,
            0,
        )
        data = {
            "A": str(av),
            "B": str(bv),
            "Delta": str(delta),
            "v2_A": v2(av),
            "v2_B": v2(bv),
            "v2_Delta": v2(delta),
            "v2_U": str(vu),
            "v2_a": str(va),
            "v2_b": str(vb),
            "v2_h": str(vh),
            "torsion_cubic_coefficient_v2": {
                "leading": "0",
                "linear": str(2 + va - 2 * vh),
                "constant": str(1 - vh),
            },
            "after_T_pi_q_pi_cubed_two": {
                "leading": "1",
                "linear_coefficient_v2": str(2 + va - 2 * vh - Fraction(2, 3)),
                "constant_coefficient_v2": "0",
                "constant_coefficient": "1/h",
            },
        }
        if name == "C":
            xv = rational(dual.subs(z, value))
            data["dual_x"] = str(xv)
            data["v2_dual_x"] = v2(xv)
            data["v2_normalized_dual_x"] = str(v2(xv) - vu)
            assert data["v2_normalized_dual_x"] == "2/3"
        entry["curves"][name] = data
    ordinary.append(entry)
# Rational norm data record both conjugate raw ordinates at the anchors/targets.
ordinate_data = []
for value in [
    sp.Rational(5),
    sp.Rational(-27),
    sp.Rational(-11),
    sp.Rational(-729, 11),
]:
    item = {
        "z": str(value),
        "z_mod_8": int(sp.numer(value)) * pow(int(sp.denom(value)), -1, 8) % 8,
        "raw_ordinates": [],
    }
    assert item["z_mod_8"] == 5
    for px, py in points:
        reduced = sp.Poly(sp.rem(py, s * s - value, s), s)
        c, d = reduced.nth(0), reduced.nth(1)
        norm = sp.cancel(c * c - value * d * d)
        nv = v2(rational(norm))
        assert nv == 18
        item["raw_ordinates"].append(
            {
                "constant": str(c),
                "s_coefficient": str(d),
                "norm": str(norm),
                "v2_norm": nv,
                "half_norm_v2": "9",
            }
        )
    ordinate_data.append(item)
result = {
    "schema": "dyadic-diagonal-formulas-v1",
    "raw_ordinate_identities": {
        "y_A_div_minus_108": "(z+27)(z+8s+3)-128s",
        "y_B_div_108": "128+(z+27)(z-5)",
        "relation": "z=s^2",
    },
    "curves": records,
    "translated_model": {"equation": "Y^2+hY=X^3+aX", "relation": "h^2=4b"},
    "nonzero_two_torsion": {
        "parameter": "T=-X/Y",
        "substitution": "X=hT/2, Y=-h/2",
        "polynomial": str(proposed),
        "degree": 3,
        "leading": "1",
        "wrong_positive_parameter_constant": "-2/h",
        "sign_control_difference": "4/h",
    },
    "dual_three_line": {
        "x": str(sp.factor(dual)),
        "normalized_x": str(dual / U),
        "normalized_sixth_power": str(sp.factor(sixth_power)),
        "base_parameter_identity": "(x3/U)^6=16*T_base^4/z^3, T_base=(z+27)/16",
        "anchor_cancellation": sixth_anchor_data,
        "division_polynomial_degree": 4,
        "division_polynomial_leading": "3",
        "complement": str(sp.factor(complement)),
        "complement_degree": 3,
        "complement_leading": "1",
        "ordinate_squared": str(ordinate_squared),
    },
    "anchor_covers": anchors,
    "ordinary_targets": ordinary,
    "specialized_raw_ordinate_norms": ordinate_data,
    "scope": "Formula and leading-coefficient checks only; no geometric extension, finite-flat kernel or trait conclusion",
}


def finite_rows():
    for p in (23, 47):
        red = lambda value: value % p
        div = lambda value, den: value * pow(den % p, -1, p) % p
        for marking in (2, 3):
            zz = marking * marking
            yy = [int(point[1].subs(s, marking)) % p for point in points]
            tests = [
                (
                    0,
                    [
                        red(
                            div(yy[0], -108)
                            - ((zz + 27) * (zz + 8 * marking + 3) - 128 * marking)
                        )
                    ],
                ),
                (1, [red(div(yy[1], 108) - (128 + (zz + 27) * (zz - 5)))]),
            ]
            for index, (AA, BB) in enumerate(curves.values()):
                aa0, bb0 = [int(value.subs(z, zz)) % p for value in (AA, BB)]
                delta = red(-16 * (4 * aa0**3 + 27 * bb0**2))
                found = next(
                    (u, hh, div(aa0, u * u), div(bb0, u**3))
                    for u in range(1, p)
                    if pow(u, 6, p) == delta
                    for hh in range(1, p)
                    if red(hh * hh - 4 * div(bb0, u**3)) == 0
                )
                u, hh, aa, bb = found
                tests.append(
                    (
                        2 + 2 * index,
                        [
                            red(-16 * (4 * aa**3 + 27 * bb * bb) - 1),
                            red(div(1 + 64 * aa**3, -27) - 16 * bb * bb),
                        ],
                    )
                )
                errors = []
                for tv in range(4):
                    xx = div(hh * tv, 2)
                    yv = div(-hh, 2)
                    equation = red(yv * yv + hh * yv - xx**3 - aa * xx)
                    errors.append(
                        red(
                            div(-8 * equation, hh**3)
                            - (tv**3 + div(4 * aa * tv, hh * hh) + div(2, hh))
                        )
                    )
                tests.append((3 + 2 * index, errors))
                if index == 1:
                    xx = int(dual.subs(z, zz)) % p
                    tests.append(
                        (
                            6,
                            [
                                red(
                                    3 * xx**4
                                    + 6 * aa0 * xx * xx
                                    + 12 * bb0 * xx
                                    - aa0 * aa0
                                )
                            ],
                        )
                    )
            for kind, values in tests:
                for control in (0, 1):
                    values_control = values[:]
                    if kind in (3, 5):
                        values_control = [v + control for v in values_control]
                    else:
                        values_control[0] += control
                    rank = int(any(red(v) for v in values_control))
                    print("case", p, marking, kind, control, rank)


if sys.argv[1:] == ["--finite"]:
    finite_rows()
else:
    assert not sys.argv[1:]
    print(json.dumps(result, indent=2, sort_keys=True))
