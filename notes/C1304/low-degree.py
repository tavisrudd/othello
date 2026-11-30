"""Exact low-degree isogeny checks. Run with sage -python."""

import json
from math import factorial

from sage.all import EllipticCurve, GF, PolynomialRing, QQ
from sage.schemes.elliptic_curves.mod_poly import classical_modular_polynomial
from sage.schemes.elliptic_curves.cm import cm_j_invariants


def group_check(curve, generator, torsion_order):
    basis = curve.gens(algorithm="mwrank_lib", proof=True, use_database=False)
    assert curve.gens_certain() and len(basis) == int(generator is not None)
    if generator is not None:
        assert basis[0] in (generator, -generator)
        assert curve.saturation([generator])[1] == 1
    pari_curve = curve.pari_curve()
    rank_bounds = [int(x) for x in pari_curve.ellrank()[:2]]
    assert rank_bounds == [len(basis), len(basis)]
    assert len(curve.torsion_points()) == pari_curve.elltors()[0] == torsion_order
    return {"coefficients": [int(x) for x in curve.a_invariants()],
            "rank_bounds": rank_bounds, "torsion_order": torsion_order}


def check_maps():
    field = PolynomialRing(QQ, "r").fraction_field()
    r = field.gen()
    t = r*(9-r**2)/8
    p = r**2*(12-r**2)
    h = 256*(27-p)/p
    w = 18-3*r**2
    assert w**3-243*w+1728*t**2-1458 == 0
    assert (h+256)**3/h**2 == -19683/(t**2*(16*t**2-27))
    assert (h+16)*(h+64) == (96*(r**2-6)/p)**2*(144-5*p)
    assert -3*h*(h+64) == (384*(r**2-6)/p)**2*(p-27)
    # The quotient's j also follows from the standard 2-isogeny on a marked root.
    a, b = 3*w, 3*w**2-243
    quotient = EllipticCurve(field, [0, -2*a, 0, a**2-4*b, 0])
    assert quotient.j_invariant() == (h+16)**3/h


def check_cm():
    ring = PolynomialRing(QQ, "t")
    t = ring.gen()
    invariants = sorted(cm_j_invariants(QQ))
    assert len(invariants) == 13
    assert [j for j in invariants if j and (1-QQ(1728)/j).is_square()] == [1728]
    for j in invariants:
        polynomial = j*t**2*(16*t**2-27)+19683
        assert not polynomial.roots(ring=QQ, multiplicities=False)
    return [int(j) for j in invariants]


def same_factor():
    curve = EllipticCurve([0, 0, 0, -30, -25])
    generator, torsion = curve(-1, 2), curve(-5, 0)
    group = group_check(curve, generator, 2)
    x8 = (8*generator)[0]
    bits = int(max(abs(x8.numerator()), x8.denominator()).nbits())
    assert bits >= 154
    for degree, coefficient, exponent in [(4, 900, 86), (2, 80, 26)]:
        assert 2*degree*factorial(2*degree-1)*coefficient**(2*degree-1) < 2**exponent

    by_value = {}
    checked = 0
    for n in range(46):
        for offset in (0, 1):
            point = n*generator + offset*torsion
            if point.is_zero():
                continue
            checked += 1
            x = 4*point[0]+20
            square = x/5
            if square.is_square():
                value = (x**2-60*x+720)/5
                by_value.setdefault(value, []).append(square)

    hits = sorted((str(r2), str(s2))
                  for value, sources in by_value.items() if value
                  for r2 in sources for s2 in by_value.get(1296/value, []))
    assert hits == [("0", "9"), ("9", "0")]
    # Independent inverse test: for each source, solve for all possible s^2,
    # with no bound or elliptic-curve enumeration on the target.
    inverse_hits = []
    for value, sources in by_value.items():
        if not value:
            continue
        radicand = (1296/value+36)/5
        if radicand.is_square():
            for s2 in {6+radicand.sqrt(), 6-radicand.sqrt()}:
                if s2.is_square():
                    inverse_hits.extend((str(r2), str(s2)) for r2 in sources)
    assert sorted(inverse_hits) == hits
    return {"group": group, "generator": [-1, 2], "height_8G_bits": bits,
            "largest_index": 45, "finite_points_tested_up_to_sign": checked,
            "ordered_squared_parameter_pairs": hits}


def degree_three():
    curve = EllipticCurve([0, 6, 0, -27, 0])
    twist = EllipticCurve([0, 18, 0, -243, 0])
    groups = [group_check(curve, None, 4), group_check(twist, None, 8)]
    assert curve.is_quadratic_twist(twist) == 3
    counts = {q: int(curve.change_ring(GF(q)).cardinality()) for q in (11, 13)}
    assert counts == {11: 8, 13: 16}
    assert all(GF(q)(3).is_square() for q in counts)
    # On y^2=x(x-3)(x+9), write y=b*sqrt(3).
    t_squared = set()
    for x, b in [(-3, 6), (9, 18)]:
        assert 3*b**2 == x*(x-3)*(x+9)
        z = -QQ(x)/3
        t_squared.add(3*(b*(z+1)/(16*z))**2)
    assert t_squared == {QQ(27)/16}
    ring = PolynomialRing(QQ, "t")
    t = ring.gen()
    field = ring.fraction_field()
    model = EllipticCurve(field, [-243, 1728*field(t)**2-1458])
    div = model.division_polynomial(3)
    x = div.parent().gen()
    assert div == 3*((x-27)*(x+9)**3 + 6912*field(t)**2*x)
    return {"rank_checks": groups, "split_prime_point_counts": counts,
            "nonzero_recovered_parameter_squared": "27/16"}


def degree_four():
    curve = EllipticCurve([0, -36, 0, 243, 0])
    group = group_check(curve, None, 4)
    assert sorted(p[0] for p in curve.torsion_points() if not p.is_zero()) == [0, 9, 27]
    ring = PolynomialRing(QQ, "h")
    field = ring.fraction_field()
    h = field.gen()
    targets = PolynomialRing(field, "Y")
    y = targets.gen()
    middle, source = (h+16)**3/h, (h+256)**3/h**2
    poly = classical_modular_polynomial(2)
    neighbors = targets(poly(targets(middle), y))
    other, rem = neighbors.quo_rem(y-source)
    assert not rem and other.degree() == 2 and other.is_monic()
    quad = h**2+560*h+64
    quart = h**4+544*h**3-8976*h**2+37120*h+64
    assert other[0]+1728*other[1] == -quad*quart/h
    assert all(not ring(f).roots(ring=QQ) for f in (quad, quart))
    return {"rational_kernel_group": group, "quadratic_target_rational_h": []}


if __name__ == "__main__":
    check_maps()
    mixed = EllipticCurve([0, 12, 0, 27, 0])
    mixed_result = group_check(mixed, None, 4)
    assert sorted(p[0] for p in mixed.torsion_points() if not p.is_zero()) == [-9, -3, 0]
    print(json.dumps({"rational_cm_values_checked": check_cm(),
                      "same_factor": same_factor(), "mixed_factor": mixed_result,
                      "degree_three": degree_three(), "degree_four": degree_four()},
                     indent=2, sort_keys=True))
