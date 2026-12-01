"""Construct integral models of the marked field from the seed's seven-torsion."""
import json

from sage.all import (PolynomialRing, QQ, QuadraticField, ZZ, gcd, matrix,
                      pari, prod, vector)

from fricke_cycle_pair import fricke_map, parameter, velu_quotient


def line_coordinates():
    field = QuadraticField(94, "a")
    u = field.gen() - 11
    v = u.galois_conjugate()
    source, target = [velu_quotient(parameter(t)) for t in (u, v)]
    curve = source.codomain()
    polys = PolynomialRing(field, "x")
    algebra = polys.quotient(polys(curve.division_polynomial(7)).monic(), "P")
    point_x = algebra.gen()

    def evaluate(rational_map, x):
        return polys(rational_map.numerator())(x) / polys(rational_map.denominator())(x)

    xs = [evaluate(curve.scalar_multiplication(i).x_rational_map(), point_x)
          for i in (1, 2, 4)]
    transport = fricke_map(v, target, source).x_rational_map()
    line_sum = sum(x + evaluate(transport, x) for x in xs)
    rational_polys = PolynomialRing(QQ, "x")
    raw = rational_polys(line_sum.minpoly().list())
    octic, image = pari(raw).polredbest(1)
    h = polys(image.modreverse().lift())(line_sum)
    assert polys(octic)(h) == 0 and raw.degree() == 8
    rows = matrix(field, [list(h**i) for i in range(8)])

    sign_square = prod(x**3 + curve.a4()*x + curve.a6() for x in xs)
    tags = PolynomialRing(algebra, "s")
    s = tags.gen()
    real_cyclotomic = tags.quotient(s**3 + s**2 - 2*s - 1, "z")
    z = real_cyclotomic.gen()
    roots = [xs[i]*z + xs[(i+1) % 3]*(z**2-2) + xs[(i+2) % 3]*(1-z-z**2)
             for i in range(3)]
    coeffs = [-prod(roots), roots[0]*roots[1]+roots[1]*roots[2]+roots[2]*roots[0],
              -sum(roots)]
    assert all(c.lift().degree() <= 0 for c in coeffs)
    invariants = [sign_square] + [c.lift()[0] for c in coeffs]
    coordinates = [rows.solve_left(vector(field, list(c))) for c in invariants]
    return list(map(int, rational_polys(octic))), coordinates


def compact_generator(equation, base_polynomial):
    x, y, z = map(pari, ("x", "y", "z"))
    rational_polys = PolynomialRing(QQ, "x")
    raw = rational_polys(pari.polresultant(base_polynomial, equation.liftall(), "z"))
    degree = raw.degree()

    def scaling_valuation(p):
        return min(c.valuation(p) // (degree-i) for i, c in enumerate(raw.list()[:-1]) if c)

    scale = prod(QQ(p)**scaling_valuation(p) for p in (2, 3, 7, 11, 47, 349))
    raw = raw(scale*rational_polys.gen()) / scale**degree
    assert raw.denominator() == 1
    reduced, image = pari.polredbest([pari(raw), [2, 3, 7, 11, 47, 349]], 1)
    assert pari(raw).subst("x", image) == 0
    original = pari.Mod(y, equation.subst("x", y))
    compact = image.modreverse().lift().subst("x", original / pari(scale))
    assert reduced.subst("x", compact) == 0
    return list(map(int, rational_polys(reduced))), compact.charpoly("x")


def soluble_shifts(polynomial):
    # A private prime outside the discriminant hits just one marked prime.
    disc = abs(polynomial.discriminant())
    values = [abs(polynomial(c)) for c in range(-256, 257)]
    assert all(v > 1 for v in values)
    all_norms = prod(values)
    survivors = []
    for shift, value in zip(range(-256, 257), values):
        cofactor = value
        common = gcd(cofactor, disc*(all_norms // value))
        while common != 1:
            cofactor //= common
            common = gcd(cofactor, common)
        if cofactor.nth_root(7, truncate_mode=True)[1]:
            survivors.append(shift)
    return survivors


def certificate():
    pari.allocatemem(100_000_000, 800_000_000, silent=True)
    octic, rows = line_coordinates()
    x, y, z = map(pari, ("x", "y", "z"))
    base_poly, h, a, _ = pari.polcompositum(pari.Polrev(octic, "z"), z*z-94, 1)[0]
    dsq, c0, c1, c2 = [sum((pari(c[0]) + a*pari(c[1]))*h**i
                            for i, c in enumerate(row)) for row in rows]
    degree32, py = compact_generator(x*x-dsq, base_poly)
    degree48, px = compact_generator(x**3+c2*x*x+c1*x+c0, base_poly)
    relative = pari.polresultant(px.subst("x", y), py.subst("x", x-y), "y")
    absolute = pari.polresultant(base_poly, relative.liftall(), "z")
    rationals = PolynomialRing(QQ, "x")
    full = PolynomialRing(ZZ, "x")(rationals(absolute))
    assert len(degree32) == 33 and len(degree48) == 49
    assert full.degree() == 96 and full.is_irreducible()

    def coordinates(poly):
        return [[str(v) for v in rationals(poly.polcoef(i).lift())]
                for i in range(poly.poldegree())]

    return {"base_polynomial": list(map(int, rationals(base_poly))),
            "quartic_over_octic_absolute": degree32, "cubic_over_KH_absolute": degree48,
            "quadratic_over_KH": coordinates(py), "cubic_over_KH": coordinates(px),
            "marked_polynomial_ascending": list(map(int, full)),
            "shift_range_inclusive": [-256, 256],
            "shifts_without_a_private_valuation_obstruction": soluble_shifts(full)}


if __name__ == "__main__":
    print(json.dumps(certificate(), sort_keys=True, indent=2))
