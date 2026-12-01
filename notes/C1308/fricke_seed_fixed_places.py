"""Check the bad-place valuation orbits for the marked degree-12 character.

The inertia assertions at 2, 7, 11 and 47 are the geometric input recorded in
report--positive-fibre-parity.org, not recomputed by this finite calculation.
At 349, split multiplicative reduction supplies the displayed Tate matrices.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from sage.all import GF, ZZ, kronecker, matrix, pari, vector

HERE = Path(__file__).resolve().parent


def compute():
    source = (HERE / 'fricke_parity_descent.json').read_bytes()
    data = json.loads(source)['seed_line_field']
    field = pari.nfinit(pari.Polrev(data['polynomial_ascending'], 'x'))
    decompositions = {}
    for p in (2, 7, 11, 47, 349):
        decomposition = sorted([[int(q.pr_get_e()), int(q.pr_get_f())]
                                 for q in field.idealprimedec(p)])
        assert decomposition == sorted(data['local_e_f'][str(p)])
        decompositions[str(p)] = decomposition
    assert kronecker(94, 349) == 1
    F = GF(7)
    T = matrix(F, [[1, 1], [0, 1]])
    frobenius = matrix(F, [[-1, 0], [0, 1]])
    assert frobenius*T*frobenius == T**(-1) and T**7 == 1
    points = [vector(F, [1, 0])] + [vector(F, [F(i), 1]) for i in range(7)]

    def projective(v):
        return tuple(v/v[1]) if v[1] else (F(1), F(0))

    def theta(g, point):
        image = g*point
        assert projective(image) == projective(point)
        index = 0 if point[0] else 1
        d = image[index] / point[index]
        return d**5 * g.det()**(-2)

    inertia_seen = set()
    orbits = []
    for point in points:
        key = projective(point)
        if key in inertia_seen:
            continue
        orbit = {projective(T**i*point) for i in range(7)}
        inertia_seen.update(orbit)
        stabilizer = [T**i*frobenius**j for i in range(7) for j in range(2)
                      if projective((T**i*frobenius**j)*point) == key]
        values = sorted({int(theta(g, point)) for g in stabilizer})
        assert len(stabilizer) * len(orbit) == 14
        orbits.append({'inertia_orbit_size': len(orbit),
                       'theta_values_on_decomposition_group': values,
                       'faithful_permutation_multiplicity': int(values == [1])})
    orbits.sort(key=lambda row: row['inertia_orbit_size'])
    assert orbits == [
        {'inertia_orbit_size': 1, 'theta_values_on_decomposition_group': [1, 6],
         'faithful_permutation_multiplicity': 0},
        {'inertia_orbit_size': 7, 'theta_values_on_decomposition_group': [1],
         'faithful_permutation_multiplicity': 1}]
    return {'schema': 1, 'line_field_certificate_sha256': sha256(source).hexdigest(),
            'line_field_bad_prime_ef': decompositions,
            'assumed_inertia_at_2_7_11_47_excludes_theta': True,
            'split_multiplicative_349_orbits': orbits,
            'bad_prime_orbit_faithful_multiplicity': 1,
            'ordinary_unit_faithful_rank': 4,
            'fixed_S_unit_faithful_rank': 5,
            'residual_saturation_and_class_group_computed': False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    output = json.dumps(compute(), sort_keys=True, separators=(',', ':')) + '\n'
    if args.check:
        if output != Path(__file__).with_suffix('.json').read_text():
            raise SystemExit('Fixed-place certificate differs from replay')
        print('Fixed-place certificate verified')
    else:
        print(output, end='')


if __name__ == '__main__':
    main()
