"""Construct marked horizontal isogeny chains on both CM genus orbits.

This uses the negative-trace models: the marked Frobenius eigenvalues on
2^8 and 47 are 1 and -6, respectively. The two possible 2-power chains
are distinguished by a rational point of exact order 256.
"""
import argparse
import hashlib
import json
from pathlib import Path

from sage.all import EllipticCurve_from_j, GF, PolynomialRing, classical_modular_polynomial

HERE = Path(__file__).resolve().parent


def compute():
    source = (HERE / 'fricke_seed_heegner_residue.json').read_bytes()
    data = json.loads(source)
    F = GF(349)
    R = PolynomialRing(F, 'z')
    row = data['mod_349'][0]
    plus, minus = R(row['plus_ascending']), R(row['minus_ascending'])
    L = F.extension(plus, 'j')
    j0 = L.gen()
    j1 = minus.change_ring(L).roots(multiplicities=False)[0]
    def vector(x):
        return [int(c) for c in x.polynomial().padded_list(6)]
    def fingerprint(f):
        coeffs = [vector(c) for c in f.kernel_polynomial().list()]
        raw = json.dumps(coeffs, separators=(',', ':')).encode()
        return hashlib.sha256(raw).hexdigest()
    def horizontal(curve, degree):
        return [f for f in curve.isogenies_prime_degree(degree)
                if plus(f.codomain().j_invariant()) == 0 or minus(f.codomain().j_invariant()) == 0]
    results = []
    for initial in (j0, j1):
        E = EllipticCurve_from_j(initial)
        assert E.trace_of_frobenius() == -56229350
        n = int(E.cardinality())
        assert n % 2048 == 0 and n % 4096 != 0
        for trial in range(349):
            x = L(trial)
            if not E.is_x_coord(x):
                continue
            Q = (n // 2048) * E.lift_x(x)
            if 128*Q != E(0) and 256*Q == E(0):
                break
        else:
            raise ArithmeticError('No deterministic rational point of order 256')
        first_x = (128*Q)[0]
        curve = E
        previous = None
        chain2 = []
        for step in range(8):
            candidates = horizontal(curve, 2)
            if step == 0:
                candidates = [f for f in candidates if f.kernel_polynomial()(first_x) == 0]
            else:
                candidates = [f for f in candidates if f.codomain().j_invariant() != previous]
            assert len(candidates) == 1
            f = candidates[0]
            previous = curve.j_invariant()
            curve = f.codomain()
            chain2.append({'j':vector(curve.j_invariant()), 'kernel_sha256':fingerprint(f)})
        curve = E
        previous = None
        chain47 = []
        for step in range(2):
            candidates = horizontal(curve, 47)
            if step == 0:
                candidates = [f for f in candidates
                              if [int(g.degree()) for g, e in f.kernel_polynomial().factor()] == [23]]
            else:
                candidates = [f for f in candidates if f.codomain().j_invariant() != previous]
            assert len(candidates) == 1
            f = candidates[0]
            previous = curve.j_invariant()
            curve = f.codomain()
            chain47.append({'j':vector(curve.j_invariant()), 'kernel_sha256':fingerprint(f)})
        assert chain2[-1]['j'] == chain47[-1]['j']
        results.append({'initial_j':vector(initial), 'order256_point_x_trial':trial,
                        'chain2':chain2, 'chain47':chain47})
    # The trace is invariant under replacing the minus representative by any
    # conjugate. Choose the one adjacent to the plus representative at two.
    start_plus, start_minus = results
    first_neighbor = L(start_plus['chain2'][0]['j'])
    shift, = [i for i in range(6) if j1**(349**i) == first_neighbor]
    power = 349**shift
    for i in range(7):
        assert L(start_minus['chain2'][i]['j'])**power == L(start_plus['chain2'][i+1]['j'])
    phi2 = classical_modular_polynomial(2)
    for left, right in zip(start_plus['chain47'], start_minus['chain47']):
        assert phi2(L(left['j']), L(right['j'])**power) == 0
    return {'adjacent_minus_frobenius_exponent':shift,
            'source_sha256':hashlib.sha256(source).hexdigest(),
            'base_field':'F_349[j]/(plus sextic)', 'results':results,
            'limitation':'Level chains do not evaluate the modular quotient torus coordinate.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result = (json.dumps(compute(), sort_keys=True, separators=(',', ':'))+'\n').encode()
    path = Path(__file__).with_suffix('.json')
    if args.check:
        assert result == path.read_bytes(), 'Certificate differs from replay'
        print('Heegner chains certificate verified')
    else:
        path.write_bytes(result)
        print('Wrote', path, hashlib.sha256(result).hexdigest())


if __name__ == '__main__':
    main()
