"""Check local ratios for the exact marked-ideal candidates.

The input basis is the external export from fricke_seed_maximal_order.py.
All ranks are over F_7 for the rational tame-inertia space, containing both
coefficient-conjugate components. The corresponding single theta component
has dimension five over F_49 when this rational rank is ten.
"""

import argparse
from hashlib import sha256
import json
from pathlib import Path

from sage.all import GF, PolynomialRing, matrix, vector
from fricke_seed_unit_residues import run

HERE = Path(__file__).resolve().parent


def compute(basis_path):
    relations_bytes = (HERE / 'fricke_seed_targeted_relations.json').read_bytes()
    relations = json.loads(relations_bytes)
    basis_hash = sha256(basis_path.read_bytes()).hexdigest()
    assert basis_hash == relations['maximal_basis_sha256']
    hits = relations['result']['hits_with_exact_norm_and_local_valuation_checks']
    assert len(hits) == 19 and hits[0]['basis_terms'] == [[0, 1], [49, 1]]

    def coordinates(terms):
        values = [0] * 96
        for i, sign in terms:
            values[i] += sign
        return values

    local = run(basis_path, [coordinates(hit['basis_terms']) for hit in hits])
    assert local['marked_field_sha256'] == relations['marked_field_sha256']
    rows = local['t_coefficients']
    finite = GF(7)
    u = PolynomialRing(finite, 'u')
    residue = finite.extension(u([-3, 0, 1]), 'a')
    a = residue.gen()
    polynomial = PolynomialRing(residue, 't')
    t = polynomial.gen()
    modulus = t**32

    def series(row):
        return polynomial([residue(x) + residue(y)*a
                           for x, y in row['t_coefficients'][:32]])

    def projection(value):
        normalized = polynomial(value/value[0])
        projected = polynomial.one()
        for j in range(6):
            acted = polynomial([normalized[n]*residue(5)**(j*n) for n in range(32)])
            exponent = int(finite(6)*finite(5)**(-j))
            projected = projected*pow(acted, exponent, modulus) % modulus
        # Independent first-order formula: tame projection fixes the t term.
        assert projected[1] == normalized[1]
        return projected

    def first_obstruction(projected):
        value = polynomial(projected)
        for n in range(1, 32):
            coefficient = value[n]
            if coefficient:
                if n % 7:
                    return [n, [int(c) for c in coefficient.polynomial().padded_list(2)]]
                value = value*polynomial(1 + coefficient*t**n).inverse_mod(modulus) % modulus
        return None

    def coordinates_in_residue(value):
        return vector(finite, value.polynomial().padded_list(2))

    def rank_by_depth(values):
        # Eliminate products modulo seventh powers, retaining F_7 scalars.
        pivots = {}
        for original in values:
            value = original
            for n in range(1, 32):
                coefficient = value[n]
                if not coefficient:
                    continue
                if n % 7 == 0:
                    value = value*polynomial(1 + coefficient*t**n).inverse_mod(modulus) % modulus
                    continue
                choices = pivots.setdefault(n, [])
                if choices:
                    leading = matrix(finite, [coordinates_in_residue(q[n]) for q in choices])
                    try:
                        weights = leading.solve_left(coordinates_in_residue(coefficient))
                    except ValueError:
                        weights = None
                    if weights is not None:
                        for weight, choice in zip(weights, choices):
                            value = value*pow(choice.inverse_mod(modulus), int(weight), modulus) % modulus
                        assert value[n] == 0
                        continue
                choices.append(value)
                break
        return {str(n): len(choices) for n, choices in sorted(pivots.items()) if choices}

    assert rows[0]['unit']
    alpha = series(rows[0])
    candidates = []
    ratio_classes = []
    numerator_classes = []
    eligible_coordinates = []
    for index, row in enumerate(rows[1:], 1):
        if not row['unit']:
            candidates.append({'row': index, 'unit': False})
            continue
        numerator = series(row)
        ratio = numerator*alpha.inverse_mod(modulus) % modulus
        projected = projection(ratio)
        obstruction = first_obstruction(projected)
        assert obstruction is None or obstruction[0] in (1, 13, 19, 25, 31)
        logarithmic = t * projected.derivative() * projected.inverse_mod(modulus) % modulus
        additive = [int(c) for n in (1, 13, 19, 25, 31)
                    for c in logarithmic[n].polynomial().padded_list(2)]
        eligible = hits[index]['marked_valuations'] == hits[0]['marked_valuations']
        candidates.append({'row': index, 'unit': True, 'eligible': eligible,
                           'first_obstruction': obstruction, 'additive_coordinates': additive})
        if eligible:
            eligible_coordinates.append(additive)
        ratio_classes.append(projected)
        numerator_classes.append(projection(numerator))

    return {
        'schema': 1,
        'relations_sha256': sha256(relations_bytes).hexdigest(),
        'basis_sha256': basis_hash,
        'evaluator_sha256': sha256((HERE / 'fricke_seed_unit_residues.py').read_bytes()).hexdigest(),
        'alpha_unit': True,
        'candidates': candidates,
        'ranks_are_over': 'F_7',
        'ratio_rank_by_depth': rank_by_depth(ratio_classes),
        'numerator_rank_by_depth': rank_by_depth(numerator_classes),
        'eligible_ratio_rank_F7': int(matrix(finite, eligible_coordinates).rank()),
        'additive_coordinate_depths': [1, 13, 19, 25, 31],
        'independent_depth_one_check': True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('basis', type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    output = json.dumps(compute(args.basis), sort_keys=True, separators=(',', ':')) + '\n'
    if args.check:
        if output != Path(__file__).with_suffix('.json').read_text():
            raise SystemExit('Local ratio certificate differs from replay')
        print('Local ratio certificate verified')
    else:
        print(output, end='')


if __name__ == '__main__':
    main()
