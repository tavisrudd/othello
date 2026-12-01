"""Compute local repair equations for the marked seven-dimensional kernel.

Candidate source elements are integral elements in the exported maximal-order
basis.  All matrix ranks and exponents are over F_7.  A solution repairs the
recorded two valuations only modulo seven; extra primes remain a separate gate.
"""
import argparse
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
from fractions import Fraction

from sage.all import GF, PolynomialRing, matrix, vector, ZZ, pari
from fricke_seed_unit_residues import run
from fricke_seed_targeted_relations import basis_values, lift_mark, norm_records

HERE = Path(__file__).resolve().parent


def coords(terms):
    row = [0] * 96
    for i, sign in terms:
        row[i] += sign
    return row


def source_rows(data):
    if isinstance(data, list):
        return data
    if 'candidates' in data:
        return data['candidates']
    if 'result' in data and 'candidates' in data['result']:
        return data['result']['candidates']
    if 'result' in data and 'selected_sources' in data['result']:
        return data['result']['selected_sources']
    raise ValueError('Unrecognized source pool format')


def minimum_support(equations, target, max_support):
    field = equations.base_ring()
    count = equations.ncols()
    for weight in range(max_support + 1):
        witnesses = []
        for indices in combinations(range(count), weight):
            sub = equations.matrix_from_columns(indices)
            try:
                particular = sub.solve_right(target)
            except ValueError:
                continue
            kernel = sub.right_kernel_matrix()
            for coefficients in product(range(7), repeat=kernel.nrows()):
                solution = particular + vector(field, coefficients)*kernel
                if all(solution):
                    witnesses.append([[int(i), int(e)] for i, e in zip(indices, solution)])
        if witnesses:
            return {'weight': weight, 'count': len(witnesses), 'solutions': witnesses}
    return {'searched_through': max_support, 'solutions': []}


def compute(basis, source, max_support):
    source_bytes = source.read_bytes()
    source_data = json.loads(source_bytes)
    pool = source_rows(source_data)
    actual = run(basis, [coords(row['basis_terms']) for row in pool])
    if isinstance(source_data, dict):
        assert actual['basis_sha256'] == source_data['maximal_basis_sha256']
        assert actual['marked_field_sha256'] == source_data['marked_field_sha256']
        assert sha256((HERE / 'fricke_seed_targeted_relations.json').read_bytes()).hexdigest() == source_data['targeted_relation_sha256']
    field = GF(7)
    u = PolynomialRing(field, 'u')
    residue = field.extension(u([-3, 0, 1]), 'a')
    a = residue.gen()
    P = PolynomialRing(residue, 't')
    t = P.gen()
    modulus = t**32
    out = []
    for index, (candidate, local) in enumerate(zip(pool, actual['t_coefficients'])):
        if not local['unit']:
            raise ValueError(f'Candidate {index} is not a local unit at seven')
        value = P([residue(x) + residue(y)*a for x, y in local['t_coefficients'][:32]])
        derivative = t*value.derivative()*value.inverse_mod(modulus) % modulus
        local_coordinates = [int(c) for n in (1, 13, 19, 25, 31)
                             for c in derivative[n].polynomial().padded_list(2)]
        valuations = candidate['marked_valuations']
        if len(valuations) != 2:
            raise ValueError(f'Candidate {index} has invalid marked valuations')
        out.append({'index': index, 'basis_terms': candidate['basis_terms'],
                    'local_coordinates': local_coordinates,
                    'marked_valuations': valuations})
    equations = matrix(field, [row['local_coordinates'] + row['marked_valuations']
                               for row in out]).transpose()
    target = vector(field, [0]*10 + [2, 6])
    try:
        solution = equations.solve_right(target)
        feasible = True
        assert equations*solution == target
    except ValueError:
        feasible = False
    minimum = minimum_support(equations, target, max_support) if feasible else None
    replay = None
    if feasible and minimum['solutions']:
        chosen = minimum['solutions'][0]
        signed = [[1,-5],[2,1],[3,-1],[10,-1],[19,-3],[20,3]]
        assert [[i, e % 7] for i, e in signed] == chosen
        hits_bytes = (HERE / 'fricke_seed_targeted_relations.json').read_bytes()
        hits = json.loads(hits_bytes)['result']['hits_with_exact_norm_and_local_valuation_checks']
        products = json.loads((HERE / 'fricke_seed_targeted_products.json').read_text())
        original = products['direct_product_check']['winner']
        assert all(hits[i]['marked_valuations'] == hits[0]['marked_valuations']
                   for i, _ in original)
        original_inputs = [coords(hits[0]['basis_terms'])] + [
            coords(hits[i]['basis_terms']) for i, _ in original]
        original_actual = run(basis, original_inputs)['t_coefficients']
        assert all(row['unit'] for row in original_actual)
        def series(row):
            return P([residue(x) + residue(y)*a for x, y in row['t_coefficients'][:32]])
        alpha = series(original_actual[0])
        combined = P.one()
        for (_, exponent), row in zip(original, original_actual[1:]):
            combined = combined * pow(series(row)*alpha.inverse_mod(modulus) % modulus,
                                      exponent, modulus) % modulus
        for index, exponent in signed:
            term = series(actual['t_coefficients'][index])
            if exponent < 0:
                term = term.inverse_mod(modulus)
                exponent = -exponent
            combined = combined * pow(term, exponent, modulus) % modulus
        direct = t*combined.derivative()*combined.inverse_mod(modulus) % modulus
        direct_coordinates = [int(c) for n in (1,13,19,25,31)
                              for c in direct[n].polynomial().padded_list(2)]
        assert direct_coordinates == [0]*10

        # Exact norms certify the stated valuations and show that every repair
        # element is a unit at the two earlier rational primes.
        marked = json.loads((HERE / 'fricke_seed_marked_field.json').read_text())
        basis_rows = [[Fraction(c) for c in row] for row in json.loads(basis.read_bytes())]
        pari.allocatemem(100_000_000, 700_000_000, silent=True)
        selected_norms = norm_records(marked, basis_rows,
                                      [pool[i]['basis_terms'] for i, _ in signed])
        norms = {i: norm for (i, _), (_, norm, _, _) in zip(signed, selected_norms)}
        tower_fields = [[Fraction(c) for c in marked['base_polynomial']],
                        [[Fraction(c) for c in row] for row in marked['cubic_over_KH']],
                        [[Fraction(c) for c in row] for row in marked['quadratic_over_KH']]]
        mark_residues = []
        for mark in ((367,162,39,223), (1373,897,536,369)):
            lifted = lift_mark(mark, *tower_fields, 2)
            mark_residues.append(basis_values(basis_rows, lifted, mark[0]**2))
        lifted_values = [5, 1]
        for index, exponent in signed:
            candidate = pool[index]
            norm = ZZ(norms[index])
            assert norm % 23 and norm % 76303 and norm % 7
            for j, p in enumerate((367, 1373)):
                valuation = int(norm.valuation(p))
                assert valuation == candidate['marked_valuations'][j] and valuation in (0, 1)
                mark_value = sum(sign*mark_residues[j][i]
                                 for i, sign in candidate['basis_terms']) % (p*p)
                assert (mark_value % p == 0) == (valuation == 1)
                if valuation:
                    assert mark_value != 0
                lifted_values[j] += exponent*valuation
        assert lifted_values == [0, 0]
        # The original P values 5 and 1 are certified by these explicit prime
        # witnesses, while the three old marked valuations cancel termwise.
        assert [w['product_valuation'] for w in products['private_valuation_witnesses']] == [5, 1]
        replay = {'chosen': chosen, 'signed_lift': signed, 'direct_local_coordinates': direct_coordinates,
                  'integer_valuations_367_1373': lifted_values,
                  'old_marked_valuations': [0,0,0],
                  'original_products_sha256': sha256((HERE / 'fricke_seed_targeted_products.json').read_bytes()).hexdigest(),
                  'relations_sha256': sha256(hits_bytes).hexdigest()}
    return {'schema': 1, 'source_sha256': sha256(source_bytes).hexdigest(),
            'basis_sha256': actual['basis_sha256'], 'field': 'F_7',
            'coordinate_depths': [1, 13, 19, 25, 31], 'rows': out,
            'rank': int(equations.rank()), 'local_rank': int(equations[:10, :].rank()),
            'local_kernel_dimension': int(equations.ncols() - equations[:10, :].rank()),
            'valuation_rank_on_local_kernel': int(equations.rank() - equations[:10, :].rank()),
            'affine_solution_dimension': int(equations.ncols() - equations.rank()),
            'target': list(map(int, target)),
            'target_feasible': feasible, 'minimum_support': minimum, 'direct_replay': replay}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('basis', type=Path)
    parser.add_argument('source', type=Path)
    parser.add_argument('--max-support', type=int, default=6)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result = compute(args.basis, args.source, args.max_support)
    output = json.dumps(result, sort_keys=True, separators=(',', ':')) + '\n'
    if args.check:
        if output != Path(__file__).with_suffix('.json').read_text():
            raise SystemExit('Repair local certificate differs from replay')
        print('Repair local certificate verified')
    else:
        print(output, end='')


if __name__ == '__main__':
    main()
