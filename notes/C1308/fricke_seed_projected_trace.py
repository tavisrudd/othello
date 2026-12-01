"""Compute the faithful projected trace of a marked field element at the Fricke seed."""

import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

from sage.all import NumberField, PolynomialRing, QQ, pari

from fricke_seed_product_order import BASE_DEGREE, DEGREE, canonical_json
from fricke_seed_trace_support import analyze, lower_polygon

HERE = Path(__file__).resolve().parent


class MarkedTrace:
    def __init__(self, data):
        self.base = pari.Polrev(data["base_polynomial"], "z")
        base_field = NumberField(PolynomialRing(QQ, 'z')(data['base_polynomial']), 'a')
        cubic = PolynomialRing(base_field, 'x')(
            [base_field(row) for row in data['cubic_over_KH']] + [1])
        # Use the same discriminant root as the certified inertia automorphism.
        root = base_field(cubic.discriminant()).sqrt(all=True)[0]
        self.cubic = pari.Polrev([self.coefficient(row) for row in data["cubic_over_KH"]]
                                + [1], "y")
        assert not data["quadratic_over_KH"][1]
        self.y_squared = -self.coefficient(data["quadratic_over_KH"][0])
        self.x = pari.Mod(pari("y"), self.cubic)
        delta = self.coefficient(root.vector()) / self.cubic.deriv().subst("y", self.x)
        central = -self.cubic.polcoef(2)-self.x
        self.orbit_x = [self.x, (central-delta)/2, (central+delta)/2]
        assert len({str(v) for v in self.orbit_x}) == 3
        assert all(self.cubic.subst("y", v) == 0 for v in self.orbit_x)
        assert self.orbit_x[1].lift().subst("y", self.orbit_x[1]) == self.orbit_x[2]

    def coefficient(self, row):
        return pari.Mod(pari.Polrev([pari(str(v)) for v in row], "z"), self.base)

    def multiply(self, left, right):
        a, b = left
        c, d = right
        return (a*c + b*d*self.y_squared, a*d + b*c)

    def relative_polynomial(self, row):
        """Use tower coordinates z^k X^j Y^i with k varying fastest."""
        if len(row) != DEGREE:
            raise ValueError("A tower coordinate vector must have 96 entries")
        polynomials = [pari.Polrev([self.coefficient(row[i+j:i+j+BASE_DEGREE])
                                    for j in range(0, 3*BASE_DEGREE, BASE_DEGREE)], "y")
                       for i in (0, 3*BASE_DEGREE)]
        # Replace alpha^{-1} by its quadratic conjugate. Their ratio is
        # fixed by inversion, so it cancels in gamma / conjugate(gamma).
        gamma = (1, 0)
        for x, sign, exponent in zip(self.orbit_x, (-1, -1, 1), (1, 2, 3)):
            factor = (polynomials[0].subst("y", x), sign*polynomials[1].subst("y", x))
            for _ in range(exponent):
                gamma = self.multiply(gamma, factor)
        a, b = gamma
        norm = a*a-self.y_squared*b*b
        if not norm:
            raise ValueError("The projected trace requires a nonzero field element")
        trace = pari.Mod(4*a*a/norm-2, self.cubic)
        return trace.charpoly("x")

    def absolute_coefficients(self, relative):
        absolute = pari.polresultant(self.base, relative.liftall(), pari("z"))
        assert absolute.poldegree() == 48 and absolute.polcoef(48) == 1
        return [QQ(absolute.polcoef(i)) for i in range(49)]

    def mixed_seventh_power(self):
        """Coordinates of (X+Y)^7, an input with nonzero but divisible valuations."""
        power = (1, 0)
        for _ in range(7):
            power = self.multiply(power, (self.x, 1))
        return [QQ(component.lift().polcoef(j, 'y').lift().polcoef(k, 'z'))
                for component in power for j in range(3) for k in range(BASE_DEGREE)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vector", type=Path, help="JSON array of 96 rational tower coordinates")
    outputs = parser.add_mutually_exclusive_group()
    outputs.add_argument("--absolute-polynomial", action="store_true",
                         help="with --vector, return the independent rational Newton-polygon input")
    outputs.add_argument("--smith", action="store_true",
                         help="with --vector, include all sixteen invariant factors outside S")
    parser.add_argument("--check", action="store_true", help="check the built-in field examples")
    args = parser.parse_args()
    if (args.absolute_polynomial or args.smith) and not args.vector:
        parser.error("--absolute-polynomial and --smith require --vector")
    if args.vector and args.check:
        parser.error("choose --vector or --check")
    pari.allocatemem(100_000_000, 1_000_000_000, silent=True)
    field = (HERE / "fricke_seed_marked_field.json").read_bytes()
    model = MarkedTrace(json.loads(field))
    from fricke_seed_trace_ideal import analyze_cubic
    if args.vector:
        relative = model.relative_polynomial(json.loads(args.vector.read_text()))
        if args.absolute_polynomial:
            result = [str(c) for c in model.absolute_coefficients(relative)]
        else:
            result = analyze_cubic(model.base, relative, include_smith=args.smith)
        print(canonical_json(result).decode(), end="")
        return
    x, y = BASE_DEGREE, 3*BASE_DEGREE
    row = [0]*DEGREE
    row[x] = 1
    assert model.relative_polynomial(row) == (pari("x")-2)**3
    row[y] = 1
    targeted = row.copy()
    targeted[0] = -41
    corrected = [23*c for c in targeted]
    corrected[0] += 349
    orbit_source = (HERE / "fricke_seed_prime_349.json").read_bytes()
    orbit = json.loads(orbit_source)["result"]["forward_g_orbit_z_X_Y"]
    assert [i for i, (_, xx, yy) in enumerate(orbit) if (xx+yy-41) % 349 == 0] == [0]
    absolute_norm = ((model.x-41)**2-model.y_squared).norm().norm()
    assert absolute_norm.valuation(349) == 1
    corrected_norm = ((23*model.x+corrected[0])**2-23**2*model.y_squared).norm().norm()
    assert corrected_norm.valuation(349) == 1 and corrected_norm.valuation(23) == 0
    cases = {}
    for name, vector, expected, expected_slopes in (
            ("X+Y", row, False, [2, 4, 6]),
            ("(X+Y)^7", model.mixed_seventh_power(), True, [14, 28, 42]),
            ("X+Y-41", targeted, False, [1, 2, 3]),
            ("23*(X+Y-41)+349", corrected, False, [])):
        relative = model.relative_polynomial(vector)
        ideal = analyze_cubic(model.base, relative)
        absolute = model.absolute_coefficients(relative)
        newton = analyze([Fraction(int(c.numerator()), int(c.denominator())) for c in absolute])
        slopes = [s for s in lower_polygon([(i, int(c.valuation(23)))
                                            for i,c in enumerate(absolute) if c]) if s > 0]
        assert slopes == expected_slopes
        assert newton["negative_root_valuations_divisible_by_seven"] == expected
        assert not newton["s_integral"]
        assert ideal["denominator_is_seventh_power_outside_s"] == expected
        assert not ideal["s_integral"]
        cases[name] = {"relative_test": ideal, "virtual_outside_S": expected,
                       "positive_newton_slopes_at_23": [int(s) for s in slopes],
                       "absolute_polynomial_sha256": sha256(
                           canonical_json([str(c) for c in absolute])).hexdigest()}
        if vector == corrected:
            slopes_at_4733 = lower_polygon([(i, int(c.valuation(4733)))
                                            for i,c in enumerate(absolute) if c])
            assert [s for s in slopes_at_4733 if s > 0] == [1, 2, 3]
            cases[name]["positive_newton_slopes_at_4733"] = [1, 2, 3]
    output = canonical_json({
        "schema": 1, "marked_field_sha256": sha256(field).hexdigest(),
        "weights_on_even_powers": [-1, 2, 3, 1, -2, -3],
        "prime_349_source_sha256": sha256(orbit_source).hexdigest(),
        "targeted_norm_valuation_at_349": 1,
        "inherited_X_trace": 2, "cases": cases,
    })
    if args.check:
        if output != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Projected trace certificate differs from replay")
        print("Projected trace certificate verified")
    else:
        print(output.decode(), end="")


if __name__ == "__main__":
    main()
