"""Certify a prescribed seven-isogeny over the Fricke seed's line field."""
import argparse
import json
from pathlib import Path

from sage.all import EllipticCurve, GF, QuadraticField, ZZ, pari

from fricke_cycle_pair import parameter, velu_quotient
from fricke_seed_product_order import canonical_json

HERE = Path(__file__).resolve().parent


def marked_data():
    def load(name):
        return json.loads((HERE / name).read_bytes())

    marked = load("fricke_seed_marked_field.json")
    mirror = load("fricke_seed_mirror_field.json")["result"]
    line = load("fricke_parity_descent.json")["seed_line_field"]["polynomial_ascending"]
    z, y = map(pari, ("z", "y"))
    base, _, sqrt94, _ = pari.polcompositum(pari.Polrev(line, "z"), z*z-94, 1)[0]
    assert base == pari.Polrev(marked["base_polynomial"], "z") and sqrt94**2 == 94

    def element(row):
        return pari.Mod(pari.Polrev([pari(a) for a in row], "z"), base)

    cubic = pari.Polrev([element(row) for row in
                         mirror["raw_marked_line_cubic_nonleading_coefficients"]]+[1], "y")
    constant, linear = map(element, mirror["raw_twisted_quadratic_nonleading_coefficients"])
    assert linear == 0
    curve = velu_quotient(parameter(QuadraticField(94, "a").gen()-11)).codomain()
    a4, a6 = [pari(v[0])+sqrt94*pari(v[1]) for v in (curve.a4(), curve.a6())]

    def double(x):
        return (3*x*x+a4)**2/(4*(x**3+a4*x+a6))-2*x

    x = pari.Mod(y, cubic)
    x2 = double(x)
    x4 = double(x2)
    assert double(x4) == x and x != x2
    r = (x-x2)/(x2-x4)
    assert (x2-x4)/(x4-x) == -1/(1+r)
    return base, -constant, r


def in_base(value):
    polynomial = value.lift()
    assert polynomial.poldegree("y") <= 0
    return polynomial.polcoef(0, "y")


def tate_invariants(t):
    c = t*(t-1)
    b = t*c
    b2 = (1-c)**2-4*b
    b4 = -(1-c)*b
    c4 = b2**2-24*b4
    c6 = -b2**3+36*b2*b4-216*b**2
    disc = t**7*(t-1)**7*(t**3-8*t*t+5*t+1)
    assert c4**3-c6**2 == 1728*disc
    return b, b2, c4, c6, disc


def x0_j(u):
    return (u**2+13*u+49)*(u**2+5*u+1)**3/u


def multiplicative_places(base, d, u, minus_c6):
    # A full integral basis makes the ideal numerator and denominator coprime.
    nf = pari.nfinit(base)
    denominator = nf.idealinv(nf.idealadd(1, u))
    numerator = nf.idealmul(denominator, u)
    rows = []
    for ideal, sign in ((numerator, 1), (denominator, -1)):
        norm = ZZ(nf.idealnorm(ideal))
        accounted = 1
        for prime, _ in norm.factor(proof=True):
            for place in nf.idealprimedec(prime):
                order = int(nf.idealval(u, place))
                if sign*order <= 0:
                    continue
                f = int(place.pr_get_f())
                accounted *= prime**(f*abs(order))
                assert prime not in (2, 7) and f == 1
                # The noncanonical kernel has the quadratic Tate splitting character.
                # The quadratic parts of the two kernel characters are d and -7d.
                character = d if order < 0 else -7*d
                assert nf.idealval(character, place) == 0
                residue_map = nf.nfmodprinit(place)

                def residue(value):
                    return ZZ(str(nf.nfmodpr(value, residue_map)))

                symbol = residue(character).kronecker(prime)
                # Check splitness independently on the descended short elliptic curve.
                c6_order = int(nf.idealval(minus_c6, place))
                assert c6_order % 2 == 0
                uniformizer = nf.nfbasistoalg(nf.idealappr(place))
                assert residue(minus_c6/uniformizer**c6_order).kronecker(prime) == symbol
                rows.append({"p": int(prime), "e": int(place.pr_get_e()), "f": f,
                             "v_U": order, "phi_kernel": "canonical" if order > 0 else "noncanonical",
                             "Tate_character_residue": int(residue(character)),
                             "split": bool(symbol == 1)})
        assert accounted == norm
    return sorted(rows, key=lambda row: row["p"])


def certificate():
    base, d, r = marked_data()
    ratio = (2*r-1)/(r+3)
    t = ratio/(1+ratio)
    qt = (t-1)/t
    assert qt == (2*(-1/(1+r))-1)/(3*(-1/(1+r))+2)

    def multiplier(value):
        return 1+1/value**2+1/(value-1)**2

    m = multiplier(t)
    assert multiplier(qt) == t**2*m and m != 0
    b, b2, c4, c6, disc = tate_invariants(t)
    scale2 = d*m**2
    A = in_base(-scale2**2*c4/48)
    B = in_base(-scale2**3*c6/864)
    j = in_base(c4**3/disc)
    assert j == 1728*4*A**3/(4*A**3+27*B**2)
    # In short coordinates Y is divided by delta, whose square is d.
    px = scale2*b2/12
    py_over_delta = -d*m**3*b/2
    assert d*py_over_delta**2 == px**3+A*px+B
    qb, qb2, *_ = tate_invariants(qt)
    qx = d*multiplier(qt)**2*qb2/12
    qy = -d*multiplier(qt)**3*qb/2
    slope_times_delta = (3*px**2+A)/(2*py_over_delta)
    assert slope_times_delta**2/d-2*px == qx
    assert slope_times_delta*(px-qx)/d-py_over_delta == qy
    assert qx != px

    residue = GF(7)
    u = residue(3)
    cr = u*(u-1)
    br = u*cr
    reduced = EllipticCurve(residue, [1-cr, -br, -br, 0, 0])
    p = reduced(0, 0)
    assert reduced.j_invariant() == 0 and p.order() == 7
    local_norm_orders = {name: int(value.norm().norm().valuation(7)) for name, value in
                         [("seed_ratio_minus_4", r-4), ("ratio_minus_2", ratio-2),
                          ("t_minus_3", t-3), ("Tate_discriminant", disc),
                          ("j", c4**3/disc)]}
    assert local_norm_orders == {"seed_ratio_minus_4": 4, "ratio_minus_2": 44,
                                 "t_minus_3": 44, "Tate_discriminant": 0, "j": 276}

    u0 = in_base((t**3-8*t*t+5*t+1)/(t*(t-1)))
    assert x0_j(u0) == j
    # Independent quotient j from Velu sums over the three pairs of opposite points.
    xcoords = [px, qx, scale2*(b2/12+t*(t-1))]
    assert len({str(x) for x in xcoords}) == 3
    A1 = in_base(A-10*sum(3*x*x+A for x in xcoords))
    B1 = in_base(B-14*sum(5*x**3+3*A*x+2*B for x in xcoords))
    assert 1728*4*A1**3/(4*A1**3+27*B1**2) == x0_j(49/u0)
    poles = multiplicative_places(base, d, u0, 864*B)

    def coefficients(value):
        return [str(value.lift().polcoef(i, "z")) for i in range(base.poldegree())]

    return {"lambda": 2, "short_model_over_L": {"a4": coefficients(A), "a6": coefficients(B)},
            "norm_orders_at_7_from_degree_48": local_norm_orders,
            "poles_of_j": poles,
            "Tate_model_reduction": {"coefficients": [int(a) for a in reduced.a_invariants()],
                                     "discriminant": int(reduced.discriminant()),
                                     "group_order": int(reduced.cardinality()),
                                     "marked_point_order": int(p.order())}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = canonical_json(certificate())
    if args.check:
        if result != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Prescribed isogeny certificate differs from replay")
    else:
        print(result.decode(), end="")
