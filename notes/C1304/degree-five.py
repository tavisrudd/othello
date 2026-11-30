"""Degree-five checks for the cubic pencil. Run with sage -python."""

import json
from math import factorial

from sage.all import EllipticCurve, GF, PolynomialRing, QQ, ZZ, prime_range
from sage.schemes.elliptic_curves.mod_poly import classical_modular_polynomial


def abc(h):
    return h*h + 10*h + 5, h*h + 22*h + 125, h*h + 250*h + 3125


def group(curve, wanted):
    basis = curve.gens(proof=True, algorithm="mwrank_lib", use_database=False)
    assert curve.gens_certain() and basis == wanted
    pari = curve.pari_curve()
    assert list(pari.ellrank()[:2]) == [len(wanted)] * 2
    assert pari.elltors()[0] == len(curve.torsion_points()) == 2
    if basis:
        assert curve.saturation(basis)[1] == 1


def verify_maps(phi):
    field = PolynomialRing(QQ, "h").fraction_field()
    h = field.gen()
    a, b, c = abc(h)
    j, target = a**3/h, c**3/h**5
    assert phi(j, target) == 0 and abc(125/h)[0]**3/(125/h) == target
    assert j-1728 == b*(h*h+4*h-1)**2/h
    assert target-1728 == b*(h*h-500*h-15625)**2/h**5
    assert 5*abc(125/h)[1]/abc(125/h)[0] == 125*b/c


def preimages(x):
    a, b, c = x-5, 10*x-110, 5*x-625
    if not a:
        return [-c/b]
    discriminant = b*b-4*a*c
    if not discriminant.is_square():
        return []
    delta = discriminant.sqrt()
    return {(-b+delta)/(2*a), (-b-delta)/(2*a)}


def rational_factor():
    curve = EllipticCurve([0, 5, 0, -5, 0])
    generator, torsion = curve(-1, 3), curve(0, 0)
    group(curve, [generator])
    bits = int((32*generator)[0].height().nbits())
    assert bits == 179 and (178-16)*20 > 3*1024
    for d, m, bits_bound in [(2, 625, 33), (4, 25, 48)]:
        assert 2*d*factorial(2*d-1)*m**(2*d-1) < 2**bits_bound
    assert 112*20 < (2*375-1)*3

    # Independently sieve index/translate pairs by enumerating smooth and
    # boundary values of the modular parameter over good finite fields.
    primes = [7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]
    survivors = {(n, e) for n in range(375) for e in (0, 1)}
    for p in primes:
        field = GF(p)
        ep = curve.change_ring(field)
        gp, tp = ep(-1, 3), ep(0, 0)
        allowed = {None, field(5)}  # infinity on E, and h=infinity
        for h in field:
            a, b, c = abc(h)
            if a and (a*b).is_square() and (b*c).is_square():
                allowed.add(5*b/a)
        def passes(pair):
            n, e = pair
            point = n*gp + e*tp
            return (None if point.is_zero() else point[0]) in allowed
        survivors = {pair for pair in survivors if passes(pair)}

    retained, exact_hits = 0, set()
    point = curve(0)
    for n in range(375):
        for e, q in enumerate((point, point+torsion)):
            if q.is_zero() or not (q[0]/5).is_square():
                continue
            retained += 1
            for h in preimages(q[0]):
                if not h:
                    continue
                a, b, c = abc(h)
                assert (a*b).is_square()
                if (b*c).is_square():
                    exact_hits.add(h)
        point += generator
    # Recompute surviving indices via PARI and check polynomial roots over QQ.
    pari = curve.pari_curve()
    ring = PolynomialRing(QQ, "h")
    variable = ring.gen()
    a, b, c = abc(variable)
    sieve_hits = set()
    for n, e in survivors:
        candidate = pari.ellmul([-1, 3], n)
        if e:
            candidate = pari.elladd(candidate, [0, 0])
        if len(candidate) == 1:
            continue
        equation = QQ(candidate[0])*a - 5*b
        for h in equation.roots(ring=QQ, multiplicities=False):
            if h and (a(h)*b(h)).is_square() and (b(h)*c(h)).is_square():
                sieve_hits.add(h)
    assert not exact_hits and sieve_hits == exact_hits
    return dict(generators=[[-1, 3]], torsion_order=2, height_32G_bits=bits,
                maximum_index=374, finite_square_class_points=retained,
                finite_field_survivors=len(survivors), nonzero_modular_parameters=[])


def conjugate_factors(phi):
    ring = PolynomialRing(QQ, "F")
    f = ring.gen()
    outer = PolynomialRing(ring, "y")
    y = outer.gen()
    poly = outer(phi(outer(f), y))
    reflected = sum(poly[i]*(1728*y)**i*(y-1728)**(6-i) for i in range(7))
    res = poly.resultant(reflected)
    assert res.degree() == 72 and not res.roots(ring=QQ)
    witnesses = []
    for factor, multiplicity in res.factor():
        integral = (factor * factor.denominator()).change_ring(ZZ)
        for p in prime_range(2, 2000):
            reduced = integral.change_ring(GF(p))
            if reduced.degree() == integral.degree() and not reduced.roots():
                witnesses.append([int(factor.degree()), int(multiplicity), int(p)])
                break
        else:
            raise AssertionError("Missing a projective root obstruction")
    return dict(degree=72, factors_degree_multiplicity_prime=witnesses)


if __name__ == "__main__":
    phi = classical_modular_polynomial(5)
    verify_maps(phi)
    mixed = EllipticCurve([0, -250, 0, 3125, 0])
    group(mixed, [])
    assert mixed.torsion_points() == [mixed(0), mixed(0, 0)]
    print(json.dumps(dict(f_to_f=rational_factor(), f_to_g_rank=0,
                          conjugates=conjugate_factors(phi)), indent=2, sort_keys=True))
