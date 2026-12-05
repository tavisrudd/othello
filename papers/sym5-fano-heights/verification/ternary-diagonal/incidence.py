"""Generic incidence recipes over Q(t), using the published residual conic."""

import json
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parent


def certify(root_coefficients, point_formulas):
    t, n, v, s = sp.symbols("t n v s")
    field = sp.QQ.frac_field(t)

    def constant(a, b):
        return t * (a**3 + a * a * b - 2 * a * b * b - b**3) - 3 * a * b * (a + b)

    output = []
    for item, expected in zip(
        json.loads((ROOT / "incidence-inputs.json").read_text())["charts"],
        point_formulas,
        strict=True,
    ):
        a, b, x, y, w = [sp.sympify(c, locals={"n": n}) for c in item["coordinates"]]
        ag, bg, cg, dg = item["transport_matrix_F5"]
        assert (ag * dg - bg * cg) % 5 == 1
        labels = [None, 0, 1, 4, 2, 3]
        permutation = []
        for label in labels:
            numerator, denominator = (
                (ag, cg)
                if label is None
                else ((ag * label + bg) % 5, (cg * label + dg) % 5)
            )
            image = None if not denominator else numerator * pow(denominator, -1, 5) % 5
            permutation.append(labels.index(image))
        inverse_edges = [
            tuple(permutation.index(i) for i in edge) for edge in [(2, 3), (4, 5)]
        ]
        vector = [
            sum(
                coefficient * (int(i == plus) - int(i == minus))
                for coefficient, (plus, minus) in zip(
                    (n, 1), inverse_edges, strict=True
                )
            )
            for i in range(6)
        ]
        derived = [
            vector[0] + vector[1],
            vector[2] + vector[3],
            vector[0] - vector[1],
            vector[2] - vector[3],
            vector[4] - vector[5],
        ]
        assert all(
            sp.expand(left - right) == 0
            for left, right in zip(derived, (a, b, x, y, w), strict=True)
        )
        lw = -(t + 3) * a - 3 * b
        ly = t * a + (t + 3) * b
        cubic = (
            constant(a, b)
            + (3 * a - t * b) * x * x
            + ly * y * y
            + 2 * t * x * y * w
            + lw * w * w
        )
        assert sp.expand(cubic) == 0
        poly = lambda value: sp.Poly(value, n, domain=field)
        q = poly(ly * lw - (t * x) ** 2)
        assert (
            sp.expand(q.as_expr() - sp.sympify(item["q"], locals={"t": t, "n": n})) == 0
        )
        inverse = sp.invert(poly(lw), q)
        u = (poly(t * x) * inverse) % q
        r = ((poly(w) + u * poly(y)) * inverse) % q
        m = t * t + 3 * t + 9
        ca, cb = (-3 * v - t - 3) / m, ((t + 3) * v + t) / m
        f = sp.Poly(sp.cancel(-constant(ca, cb) - (3 * ca - t * cb) * v / t**2), v)
        alpha, beta, _, _ = f.all_coeffs()
        xx = (alpha * u**2 + beta / 3) % q
        yy = (alpha * r) % q
        assert xx.degree() == yy.degree() == 1
        slope = sp.cancel(yy.nth(1) / xx.nth(1))
        sum_x = sp.cancel(slope**2 - 2 * xx.nth(0) + xx.nth(1) * q.nth(1) / q.nth(2))
        sum_y = sp.cancel(slope * (xx.nth(0) - sum_x) - yy.nth(0))
        marked_t = 6 / (s - 1)
        k = 18 * (s * s + 3) / (s - 1)
        raw = [
            sp.factor(value.subs(t, marked_t) * k**degree)
            for value, degree in [(sum_x, 2), (sum_y, 3)]
        ]
        for value, wanted in zip(raw, expected, strict=True):
            assert sp.cancel(value - wanted) == 0
        z = ((t + 6) / t) ** 2
        ra, rb = root_coefficients
        zsymbol = next(iter(ra.free_symbols))
        ra, rb = ra.subs(zsymbol, z), rb.subs(zsymbol, z)
        root_scale = 18 * (z + 3) / (((t + 6) / t) - 1)
        assert (
            yy**2 * root_scale**6
            - (xx**3 * root_scale**6 + xx * ra * root_scale**2 + rb)
        ) % q == 0
        factors = {
            "q_leading": q.LC(),
            "q_discriminant": q.discriminant(),
            "resultant_Lw": q.resultant(poly(lw)),
            "resultant_ordinate_numerator": q.resultant(poly(w * lw + t * x * y)),
            "chord_X_linear": xx.nth(1),
            "m": m,
            "root_scale": root_scale,
            "incidence_cubic_leading": alpha,
            "incidence_cubic_discriminant": sp.discriminant(f.as_expr(), v),
        }
        witnesses = {}
        for name, value in factors.items():
            num, den = sp.fraction(sp.cancel(value))
            assert num != 0 and den != 0
            witnesses[name] = {
                "numerator": str(sp.factor(num)),
                "denominator": str(sp.factor(den)),
            }
        cleared = {}
        for name, value in [("u", u.as_expr()), ("r", r.as_expr())]:
            num, den = sp.fraction(sp.cancel(value))
            assert sp.Poly(num, t, n, domain=sp.ZZ) and sp.Poly(den, t, n, domain=sp.ZZ)
            assert den != 0
            cleared[name] = {
                "numerator": str(sp.factor(num)),
                "denominator": str(sp.factor(den)),
            }
        output.append(
            {
                "bivariate_incidence_coordinates": cleared,
                "name": item["name"],
                "q": str(sp.factor(q.as_expr())),
                "generic_sum": list(map(str, raw)),
                "nonzero_rational_factors": witnesses,
            }
        )
    return output
