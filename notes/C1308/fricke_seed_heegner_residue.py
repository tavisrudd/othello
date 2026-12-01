"""Compute the genus-character specialization of CM j-invariants at 349.

The principal ideal class is assigned character +1. The computation forgets
all X_0(N) level structure and does not evaluate a modular quotient map.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path

from sage.all import ComplexBallField, EllipticCurve_from_j, GF, PolynomialRing, QuadraticField, ZZ, classical_modular_polynomial, hilbert_class_polynomial, kronecker


def compute():
    H = hilbert_class_polynomial(-231)
    K = QuadraticField(77, 'w')
    w = K.gen()
    factors = [f for f, multiplicity in H.change_ring(K).factor() for _ in range(multiplicity)]
    assert len(factors) == 2 and all(f.degree() == 6 for f in factors)
    assert factors[0]*factors[1] == H.change_ring(K)
    C = ComplexBallField(180)
    tau = (-1+C(-231).sqrt())/2
    principal = tau.modular_j()
    def ball(c):
        pair = K(c).list()
        return C(pair[0])+C(pair[1])*C(77).sqrt()
    values = [sum(ball(c)*principal**i for i, c in enumerate(f.list())) for f in factors]
    assert sum(value.contains_zero() for value in values) == 1
    plus = factors[next(i for i, value in enumerate(values) if value.contains_zero())]
    minus = next(f for f in factors if f != plus)
    assert (plus[5] - plus[5].galois_conjugate()) > 0
    # Ideal classes use the explicit prime ordering and generators returned here.
    CM = QuadraticField(-231, 'a')
    a = CM.gen()
    group = CM.class_group()
    assert list(group.invariants()) == [6, 2]
    selected = {p: CM.primes_above(p)[0] for p in (2, 47, 349)}
    ideal2, ideal47, ideal349 = (group(selected[p]) for p in (2, 47, 349))
    assert all(t.order() == 6 for t in (ideal2, ideal47, ideal349))
    assert ideal2**2 == ideal349**2
    assert ideal2*ideal47 == ideal349**3
    assert selected[2].residue_field()((a-1)/2) == 0
    assert selected[47].residue_field()(a) == 2
    assert selected[349].residue_field()(a) == 80
    beta = 48270459
    theta_values = [(beta+1)//2 % n for n in (256, 2209, 349)]
    assert theta_values == [62, 1905, 135]
    marked2 = ideal2**-1
    marked47 = ideal47
    marked349 = ideal349**-1
    assert marked2**8 * marked47**2 == marked349**4
    theta = (1+a)/2
    pi = 26016911 + 4195528*theta
    assert pi.norm() == 349**6 and pi.trace() == 56229350
    assert (26016911+4195528*135) % 349 == 0
    assert (26016911+4195528*1905) % 2209 == 53
    assert (26016911+4195528*62) % 256 == 255
    assert ZZ(4195528).valuation(2) == 3 and ZZ(4195528).valuation(47) == 0
    F = GF(349)
    assert kronecker(-231,349) == kronecker(77,349) == 1
    roots = sorted(int(z) for z in F(77).sqrt(all=True))
    R = PolynomialRing(F, 'x')
    def reduce_factor(f, root):
        def red(c):
            p = K(c).list()
            return F(p[0])+F(root)*F(p[1])
        return R([red(c) for c in f.list()])
    rows = []
    for root in roots:
        a, b = reduce_factor(plus, root), reduce_factor(minus, root)
        assert a.is_irreducible() and b.is_irreducible() and a.gcd(b) == 1
        assert a*b == R(H)
        rows.append({'sqrt77_residue':root, 'plus_ascending':[int(c) for c in a.list()],
                     'minus_ascending':[int(c) for c in b.list()]})
    # Both horizontal 2-neighbors lie in the opposite genus orbit. Their
    # ordering still requires a prime orientation (or a chosen level kernel).
    R = PolynomialRing(F, 'z')
    plus_mod = R(rows[0]['plus_ascending'])
    minus_mod = R(rows[0]['minus_ascending'])
    field = F.extension(plus_mod, 'j')
    j = field.gen()
    neighbors = [root for root, mult in minus_mod.change_ring(field).roots()
                 if classical_modular_polynomial(2)(j, root) == 0]
    assert len(neighbors) == 2
    assert neighbors[0]**(349**2) == neighbors[1] or neighbors[1]**(349**2) == neighbors[0]
    other_j = minus_mod.change_ring(field).roots(multiplicities=False)[0]
    traces = [int(EllipticCurve_from_j(j0).trace_of_frobenius())
              for j0 in (j, other_j)]
    assert all(abs(t) == int(pi.trace()) for t in traces)
    def pairs(f):
        return [[str(v) for v in K(c).list()] for c in f.list()]
    return {'discriminant':-231, 'prime':349, 'hilbert_degree':int(H.degree()),
            'beta':beta, 'theta_mod_256_2209_349':theta_values,
            'beta_marked_classes':{'2':[int(x) for x in marked2.exponents()],
                                   '47':[int(x) for x in marked47.exponents()],
                                   '349':[int(x) for x in marked349.exponents()]},
            'beta_class_relation':'p2^8*p47^2 = p349^4',
            'frobenius_theta_coefficients':[26016911, 4195528],
            'frobenius_trace':int(pi.trace()), 'sample_curve_traces':traces,
            'frobenius_eigenvalues_mod_256_2209':[255, 53],
            'frobenius_b_valuations_at_2_47':[3, 0],
            'horizontal_two_neighbors':2,
            'horizontal_two_neighbor_frobenius_separation':2,
            'class_group_invariants':[6, 2],
            'selected_ideal_classes':{str(p):[int(x) for x in group(I).exponents()]
                                      for p, I in selected.items()},
            'selected_prime_orientation':{'2':'(a-1)/2 = 0', '47':'a = 2', '349':'a = 80'},
            'class_relations':['p2^2 = p349^2', 'p2*p47 = p349^3'],
            'orientation_warning':'Artin and inverse Artin conventions reverse all directions',
            'plus_sextic_ascending_in_sqrt77':pairs(plus),
            'minus_sextic_ascending_in_sqrt77':pairs(minus), 'mod_349':rows,
            'plus_label':'principal class, certified with complex-ball modular j',
            'limitation':'j alone forgets the level structure and quotient torus coordinate'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--check', action='store_true')
    args = p.parse_args()
    result = (json.dumps(compute(), sort_keys=True, separators=(',', ':'))+'\n').encode()
    path = Path(__file__).with_suffix('.json')
    if args.check:
        assert result == path.read_bytes(), 'Certificate differs from replay'
        print('Heegner residue certificate verified')
    else:
        path.write_bytes(result)
        print('Wrote', path, sha256(result).hexdigest())


if __name__ == '__main__':
    main()
