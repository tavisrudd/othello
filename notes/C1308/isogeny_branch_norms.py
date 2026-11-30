"""Certify twist obstructions on the cyclic branches of degrees 1, 3, 4, 5 and 19."""
import json
from functools import lru_cache

from sage.all import EllipticCurve, GF, PolynomialRing, QQ, ZZ, prime_range
from sage.schemes.elliptic_curves.mod_poly import classical_modular_polynomial

from isogeny_trace_obstruction import pencil

Z = PolynomialRing(QQ, 'z').gen()


@lru_cache(None)
def modular_polynomial(level):
    if level == 1:
        X, Y = classical_modular_polynomial(2).parent().gens()
        return Y-X
    if level != 4:
        return classical_modular_polynomial(level)
    # Two successive 2-isogenies give a cyclic 4-isogeny or one of three dual returns.
    P = classical_modular_polynomial(2)
    x, y, t = PolynomialRing(ZZ, names=['x', 'y', 't']).gens()
    composite = P(x, t).resultant(P(t, y), t)
    quotient, remainder = composite.quo_rem((x-y)**3)
    assert remainder == 0
    X, Y = P.parent().gens()
    phi = quotient(X, Y, 0)
    leading = phi.monomial_coefficient(Y**6)
    assert abs(leading) == 1
    return leading*phi


def modular_data(level, j):
    phi = modular_polynomial(level)
    x, y = phi.parent().gens()
    return [Z.parent()(f(j, Z)) for f in (phi, phi.derivative(x), phi.derivative(y))]


def twist_residues(curve, level, derivatives, model, factor, p):
    field = GF(p)
    polynomial = factor.change_ring(field)
    if not polynomial.is_squarefree():
        return
    num, den, a, b = [v.change_ring(field) % polynomial for v in model]
    if den.gcd(polynomial).degree():
        return
    j_neighbour = num*den.inverse_mod(polynomial) % polynomial
    dx, dy = [f.change_ring(field).modular_composition(j_neighbour, polynomial)
              for f in derivatives]
    top = -field(curve.a4())*b*j_neighbour*dy % polynomial
    bottom = field(level*curve.j_invariant()*curve.a6())*a*dx % polynomial
    if polynomial.gcd(top*bottom).degree():
        return
    norm = polynomial.resultant(top)/polynomial.resultant(bottom)
    return polynomial, norm, top, bottom, a, b


def witnesses(curve, level, derivatives, model, h):
    norm_witness = point_witness = None
    for p in prime_range(5, 130):
        if level % p == 0 or curve.discriminant().valuation(p):
            continue
        data = twist_residues(curve, level, derivatives, model, h, p)
        if data is None:
            continue
        f, norm, top, bottom, a, b = data
        if norm_witness is None and not norm.is_square():
            norm_witness = [int(p), int(norm)]
        if point_witness is None:
            trace = curve.ap(p)
            for t, _ in f.roots():
                if trace and not (top(t)/bottom(t)).is_square():
                    source = EllipticCurve(GF(p), [a(t), b(t)])
                    assert source.trace_of_frobenius() == -trace
                    point_witness = [int(p), int(t), int(trace)]
                    break
        if norm_witness and point_witness:
            return {'norm_prime_and_residue': norm_witness,
                    'place_prime_z_and_target_trace': point_witness}
    raise ValueError('Twist obstruction unresolved within the specified primes')


def branches(curve, level):
    polynomial, dx, dy = modular_data(level, curve.j_invariant())
    rows = []
    for name, num, den, a, b in pencil(Z):
        equation = sum(c*num**i*den**(polynomial.degree()-i)
                       for i, c in enumerate(polynomial.list()) if c)
        assert equation.is_monic() and equation.is_squarefree()
        for factor, _ in equation.factor():
            row = {'pencil': name, 'degree': int(factor.degree()), 'constant': str(factor[0])}
            if factor == Z-81:
                assert level in (1, 3)
                target = curve
                if level == 3:
                    kernel = curve.isogenies_prime_degree(3)[0].kernel_polynomial()
                    target = curve.isogeny(kernel).codomain()
                delta = b(81)*target.a4()/(a(81)*target.a6())
                assert delta.is_square()
                assert a(81) == target.a4()*delta**2 and b(81) == target.a6()*delta**3
                row['rational_twist_square_root'] = str(delta.sqrt())
            else:
                row.update(witnesses(curve, level, (dx, dy), (num, den, a, b), factor))
            rows.append(row)
    return rows


def main():
    twist = EllipticCurve(QQ, [-68229, 6852141])
    result = {str(curve.j_invariant()): {str(n): branches(curve, n) for n in (1, 3, 4, 5, 19)}
              for curve in twist.isogeny_class()}
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
