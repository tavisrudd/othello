"""Recover the ordered CM tame markings and transport them over the horizontal edge."""

import argparse
from dataclasses import dataclass
from hashlib import shake_256
import json
from math import gcd
from pathlib import Path

from sage.all import EllipticCurve, EllipticCurve_from_j, GF, PolynomialRing

from fricke_seed_toric_edge import input_certificate
from fricke_seed_toric_dyadic import projective_lines
from fricke_seed_toric_transport import canonical_sign, coordinates, fixed_field, horner


Q = 349
TRACE = -56229350
THETA_ROOTS_32 = (3, 30)
FROBENIUS_32 = (25, 1)


@dataclass
class Midpoint:
    j: object
    base_curve: object
    curve: object
    basis32: tuple
    basis16: tuple
    lines16: tuple
    endpoints16: tuple
    endpoints32: tuple
    lines47: tuple
    endpoints47: tuple


def factor_degrees(isogeny):
    return sorted(int(f.degree()) for f, _ in isogeny.kernel_polynomial().factor())


def negative_trace_model(j, twist):
    curve = EllipticCurve_from_j(j)
    if curve.trace_of_frobenius() != TRACE:
        curve = curve.quadratic_twist(twist)
    assert curve.trace_of_frobenius() == TRACE
    assert curve.a_invariants()[:3] == (0, 0, 0)
    return curve


def rational_order256(curve):
    cardinality = Q**6 + 1 - TRACE
    assert cardinality % 4096 == 2048
    for trial in range(Q):
        x = curve.base_field()(trial)
        if curve.is_x_coord(x):
            point = (cardinality // 2048) * curve.lift_x(x)
            if (256 * point).is_zero() and not (128 * point).is_zero():
                return point
    raise ArithmeticError('No rational point of order 256 with prime-field trial abscissa')


def mixed_chain(source, conjugate, base, cm_polynomial, twist):
    initial = base(source['initial_j'])**conjugate
    unmixed_dyadic_middle = base(source['chain2'][3]['j'])**conjugate
    dyadic_start = base(source['chain47'][0]['j'])**conjugate
    curve = negative_trace_model(dyadic_start, twist)
    horizontal_point = 128 * rational_order256(curve)
    chain = []
    for step in range(9):
        edges = [f for f in curve.isogenies_prime_degree(2)
                 if cm_polynomial(f.codomain().j_invariant()) == 0]
        assert len(edges) == 2
        if step == 0:
            edge, = [f for f in edges if f.kernel_polynomial()(horizontal_point[0]) == 0]
            backward, = [f for f in edges if f is not edge]
            backward_end = backward.codomain().j_invariant()
        else:
            edge, = [f for f in edges if f.codomain().j_invariant() != previous]
        chain.append(edge)
        previous = curve.j_invariant()
        curve = edge.codomain()
    middle = negative_trace_model(chain[3].codomain().j_invariant(), twist)
    dyadic_end = chain[7].codomain().j_invariant()
    forward_end = chain[8].codomain().j_invariant()
    odd_half = middle.isogenies_prime_degree(47)
    incoming, = [f for f in odd_half if f.codomain().j_invariant() == unmixed_dyadic_middle]
    outgoing, = [f for f in odd_half if f.codomain().j_invariant() == initial]
    assert factor_degrees(incoming) == [1]*23 and factor_degrees(outgoing) == [23]
    return middle, (dyadic_start, dyadic_end), (backward_end, forward_end), (incoming, outgoing), chain


def frobenius(point):
    if point.is_zero():
        return point
    curve = point.curve()
    return curve(point[0]**(Q**6), point[1]**(Q**6))


def eigenvalues(modulus, coefficients):
    roots = [a for a in range(modulus) if (a*a-a+58) % modulus == 0]
    assert len(roots) == 2
    constant, linear = coefficients
    return {a % 32: (-(constant+linear*a)) % modulus for a in roots}


def torsion_cofactor(coefficients):
    q = Q**6
    trace0, trace1 = 2, TRACE
    for _ in range(3):
        trace0, trace1 = trace1, TRACE*trace1-q*trace0
    cardinality = q**4+1-trace1

    # Over the degree-four extension, the 2-primary group is C32 × C1024.
    # Its image under multiplication by 32 is cyclic of order 32, letting
    # us move arbitrary rational points into the full 32-torsion.
    modulus = 2048
    values = eigenvalues(modulus, coefficients)
    assert tuple(values[a] % 32 for a in THETA_ROOTS_32) == FROBENIUS_32
    orders = tuple(gcd(values[a]**4-1, modulus) for a in THETA_ROOTS_32)
    assert orders == (32, 1024)
    odd_cofactor, remainder = divmod(cardinality, orders[0]*orders[1])
    assert remainder == 0 and odd_cofactor % 2
    return odd_cofactor


def full_basis32(curve, index, odd_cofactor):
    field = curve.base_field()
    degree = field.degree()
    assert degree == 24
    generator = None
    for trial in range(200):
        data = shake_256(f'cm32:{index}:{trial}'.encode()).digest(2*degree)
        x = field([int.from_bytes(data[i:i+2], 'little') % Q for i in range(0, 2*degree, 2)])
        rhs = x**3+curve.a4()*x+curve.a6()
        if not rhs.is_square():
            continue
        point = odd_cofactor * curve(x, canonical_sign(rhs.sqrt()))
        assert (1024*point).is_zero()
        if generator is None:
            if not (512*point).is_zero():
                generator = point
                right = 32*generator
                lookup = {i*right: i for i in range(32)}
            continue
        left = point-lookup[32*point]*generator
        assert (32*left).is_zero()
        if not (16*left).is_zero() and 16*left != 16*right:
            return left, right
    raise ArithmeticError('No deterministic full 32-torsion basis')


def quotient_lines(curve, basis, modulus, endpoints, candidates):
    quotients = [[], []]
    for a, b in candidates:
        point = a*basis[0]+b*basis[1]
        assert (modulus*point).is_zero() and not ((modulus//2)*point).is_zero()
        quotient = curve.isogeny(point).codomain().j_invariant()
        for i, endpoint in enumerate(endpoints):
            if quotient == endpoint:
                quotients[i].append((a, b))
    incoming, = quotients[0]
    outgoing, = quotients[1]
    return incoming, outgoing


def apply_isogeny(isogeny, point, target, embed):
    if point.is_zero():
        return target(0)
    xmap = isogeny.x_rational_map()
    numerator, denominator = xmap.numerator(), xmap.denominator()

    def evaluate(poly):
        return horner([embed(c) for c in poly.list()], point[0])

    den = evaluate(denominator)
    if not den:
        return target(0)
    x = evaluate(numerator)/den
    derivative = (evaluate(numerator.derivative()) - x*evaluate(denominator.derivative()))/den
    y = derivative*point[1]/embed(isogeny.scaling_factor())
    return target(x, y)


def check_odd_transport(forward, source, target):
    xmap = forward.x_rational_map()
    # Check the x-map on every root of the source kernel without splitting it.
    ring = source.parent()
    num = ring(xmap.numerator()) % source
    den = ring(xmap.denominator()) % source
    assert source.gcd(den).degree() == 0
    value, power = ring.zero(), ring.one()
    for c in reversed(target.list()):
        value = (num*value+c*power) % source
        power = (den*power) % source
    assert value.is_zero()


def geometry():
    """Return the two CM midpoints in one 32-torsion field, and their forward edge."""
    residue, residue_hash = input_certificate('fricke_seed_heegner_residue.json')
    chains, _ = input_certificate('fricke_seed_heegner_chains.json')
    assert chains['source_sha256'] == residue_hash
    assert residue['prime'] == Q and residue['frobenius_trace'] == -TRACE
    assert residue['discriminant'] == -231
    theta_2, theta_47, _ = residue['theta_mod_256_2209_349']
    assert theta_2 % 32 == THETA_ROOTS_32[1]
    coefficients = residue['frobenius_theta_coefficients']
    constant, linear = coefficients
    assert (-(constant+linear*theta_47)) % 47 == -6 % 47
    odd_cofactor = torsion_cofactor(coefficients)

    prime = GF(Q)
    row, = [r for r in residue['mod_349'] if r['sqrt77_residue'] == 135]
    ring = PolynomialRing(prime, 'x')
    plus, minus = ring(row['plus_ascending']), ring(row['minus_ascending'])
    base = prime.extension(plus, 'j')
    extension = fixed_field(prime, 24)
    j_in_extension = min(plus.change_ring(extension).roots(multiplicities=False),
                         key=lambda z: coordinates(z, 24))

    def embed(value):
        return base(value).polynomial()(j_in_extension)

    twist = next(base.gen()+a for a in range(Q) if not (base.gen()+a).is_square())
    midpoints, paths = [], []
    exponents = (1, Q**chains['adjacent_minus_frobenius_exponent'])
    for i, (record, conjugate) in enumerate(zip(chains['results'], exponents)):
        middle, endpoints16, endpoints32, edges47, path = mixed_chain(
            record, conjugate, base, plus*minus, twist)
        curve = EllipticCurve(extension, [embed(middle.a4()), embed(middle.a6())])
        provisional = full_basis32(curve, i, odd_cofactor)
        temporary16 = tuple(2*point for point in provisional)
        parent_lines = quotient_lines(curve, temporary16, 16, tuple(map(embed, endpoints16)),
                                      projective_lines(16))
        candidates = [(a, b) for a, b in projective_lines(32)
                      if (a % 16, b % 16) in parent_lines]
        assert len(candidates) == 4
        lines32 = quotient_lines(curve, provisional, 32, tuple(map(embed, endpoints32)), candidates)
        points32 = tuple(a*provisional[0]+b*provisional[1] for a, b in lines32)
        for point, eigenvalue in zip(points32, FROBENIUS_32):
            assert frobenius(point) == eigenvalue*point
        assert 16*points32[0] != 16*points32[1]
        points16 = tuple(2*point for point in points32)
        lines16 = ((1, 0), (0, 1))
        edge_polynomials = tuple(edge.kernel_polynomial() for edge in edges47)
        endpoints47 = tuple(edge.codomain().j_invariant() for edge in edges47)
        midpoints.append(Midpoint(middle.j_invariant(), middle, curve, points32, points16,
                                  lines16, endpoints16, endpoints32, edge_polynomials, endpoints47))
        paths.append(path)
    left, right = midpoints
    assert paths[0][0].codomain().j_invariant() == right.endpoints16[0]
    for edge0, edge1 in zip(paths[0][1:], paths[1]):
        assert edge0.codomain().j_invariant() == edge1.codomain().j_invariant()
    assert paths[0][4].codomain().j_invariant() == right.j
    edge, = [f for f in left.base_curve.isogenies_prime_degree(2)
             if f.codomain().j_invariant() == right.j]
    forward = edge.codomain().isomorphism_to(right.base_curve) * edge
    for source, target in zip(left.lines47, right.lines47):
        check_odd_transport(forward, source, target)
    return base, extension, embed, tuple(midpoints), forward


def compute():
    base, extension, embed, midpoints, forward = geometry()
    left, right = midpoints
    P, R = left.basis32
    U, V = right.basis32
    assert apply_isogeny(forward, 16*R, right.curve, embed).is_zero()
    assert not apply_isogeny(forward, 16*P, right.curve, embed).is_zero()
    first = apply_isogeny(forward, P, right.curve, embed)
    second = apply_isogeny(forward, R, right.curve, embed)
    a, = [a for a in range(32) if a*U == first]
    b, = [b for b in range(32) if b*V == second]
    assert a % 2 and b % 4 == 2
    assert apply_isogeny(forward, P+R, right.curve, embed) == first+second
    dual = forward.dual()
    for point, image in zip((P, R), (first, second)):
        assert apply_isogeny(dual, image, left.curve, embed) == 2*point
    c, = [c for c in range(32) if c*P == apply_isogeny(dual, U, left.curve, embed)]
    d, = [d for d in range(32) if d*R == apply_isogeny(dual, V, left.curve, embed)]
    assert c % 4 == 2 and d % 2
    assert apply_isogeny(forward, R, right.curve, embed) == 2*(b//2)*V
    pairing_exponent = a*(b//2) % 16
    left_pairing = left.basis16[0].weil_pairing(left.basis16[1], 16, algorithm='pari')
    right_pairing = right.basis16[0].weil_pairing(right.basis16[1], 16, algorithm='pari')
    assert left_pairing.multiplicative_order() == right_pairing.multiplicative_order() == 16
    assert left_pairing == right_pairing**pairing_exponent
    rows = []
    for row in midpoints:
        P, R = row.basis16
        rows.append({
            'j': coordinates(row.j, 6),
            'base_curve_a4_a6': [coordinates(a, 6) for a in row.base_curve.a_invariants()[-2:]],
            'basis32_xy': [[coordinates(P[0], 24), coordinates(P[1], 24)] for P in row.basis32],
            'basis16_x_P_R_P_plus_R': [coordinates(P[0], 24) for P in (P, R, P+R)],
            'ordered_lines16': row.lines16,
            'endpoints16': [coordinates(j, 6) for j in row.endpoints16],
            'endpoints32': [coordinates(j, 6) for j in row.endpoints32],
            'ordered_kernels47_ascending': [[coordinates(c, 6) for c in f.list()]
                                            for f in row.lines47],
            'endpoints47': [coordinates(j, 6) for j in row.endpoints47],
        })
    return {
        'inputs_sha256': {name: input_certificate(name)[1] for name in (
            'fricke_seed_heegner_residue.json', 'fricke_seed_heegner_chains.json')},
        'base_modulus': list(map(int, base.modulus().list())),
        'extension_modulus': list(map(int, extension.modulus().list())),
        'base_generator_embedding': coordinates(embed(base.gen()), 24),
        'ordered_eigenvalues_theta_mod32': THETA_ROOTS_32,
        'ordered_eigenvalues_negative_trace_frobenius_mod32': FROBENIUS_32,
        'forward_kernel_theta_root_mod32': THETA_ROOTS_32[1],
        'forward_matrix_mod32_row_major': (a, 0, 0, b),
        'dual_matrix_mod32_row_major': (c, 0, 0, d),
        'right_basis_rescaling_for_forward_diag_1_2': (a, b//2),
        'right_weil_pairing_exponent_for_left_level_16': pairing_exponent,
        'ordered_47_kernels_preserved_by_forward_edge': True,
        'midpoints': rows,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    raw = (json.dumps(compute(), sort_keys=True, separators=(',', ':'))+'\n').encode()
    path = Path(__file__).with_suffix('.json')
    if args.check:
        if path.read_bytes() != raw:
            raise ValueError('Replay differs from the stored CM transport certificate')
        print('CM transport certificate verified')
    else:
        path.write_bytes(raw)


if __name__ == '__main__':
    main()
