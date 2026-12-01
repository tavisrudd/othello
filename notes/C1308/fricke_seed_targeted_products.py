"""Enumerate projective local-relation vectors and replay a shortest product."""

import argparse
from hashlib import sha256
from fractions import Fraction
from itertools import product
import json
from pathlib import Path

from sage.all import GF, PolynomialRing, matrix, vector, pari
from fricke_seed_unit_residues import run
from fricke_seed_targeted_relations import basis_values, lift_mark, norm_records

HERE = Path(__file__).resolve().parent


def compute(basis_path):
    local_bytes = (HERE / 'fricke_seed_targeted_local.json').read_bytes()
    relations_bytes = (HERE / 'fricke_seed_targeted_relations.json').read_bytes()
    local, relations = json.loads(local_bytes), json.loads(relations_bytes)
    assert sha256(basis_path.read_bytes()).hexdigest() == local['basis_sha256']
    assert sha256(relations_bytes).hexdigest() == local['relations_sha256']
    rows = [r for r in local['candidates'] if r['unit'] and r['eligible']]
    assert len(rows) == 17
    finite = GF(7)
    constraint = matrix(finite, [r['additive_coordinates'] for r in rows]).transpose()
    kernel = constraint.right_kernel_matrix()
    assert kernel.dimensions() == (7, 17) and constraint * kernel.transpose() == 0
    kernel_rows = [list(map(int, row)) for row in kernel.rows()]
    minimum, winners, total = 18, [], 0
    private_support_histogram = {}
    for lead in range(7):
        for tail in product(range(7), repeat=6-lead):
            coefficients = [0]*lead + [1] + list(tail)
            vals = [sum(coefficients[i]*kernel_rows[i][j] for i in range(7)) % 7
                    for j in range(17)]
            total += 1
            private_support = sum(value != 0 for row, value in zip(rows, vals)
                                  if row['row'] != 5) + (sum(vals) % 7 != 0)
            private_support_histogram[private_support] = private_support_histogram.get(private_support, 0) + 1
            support = sum(x != 0 for x in vals)
            if support > minimum:
                continue
            scale = pow(next(x for x in vals if x), -1, 7)
            normalized = [x*scale % 7 for x in vals]
            if support < minimum:
                minimum, winners = support, []
            winners.append([[r['row'], x] for r, x in zip(rows, normalized) if x])
    winners.sort()
    assert total == (7**7-1)//6 and winners

    # Replay one winner directly in the actual local unit algebra, without
    # using its precomputed additive-coordinate vectors.
    hits = relations['result']['hits_with_exact_norm_and_local_valuation_checks']
    selected = winners[0]
    def coords(terms):
        row = [0]*96
        for i, sign in terms:
            row[i] += sign
        return row
    inputs = [coords(hits[0]['basis_terms'])] + [coords(hits[i]['basis_terms']) for i, _ in selected]
    actual = run(basis_path, inputs)['t_coefficients']
    assert all(row['unit'] for row in actual)
    poly7 = PolynomialRing(finite, 'u')
    residue = finite.extension(poly7([-3, 0, 1]), 'a')
    a = residue.gen()
    P = PolynomialRing(residue, 't')
    t = P.gen()
    modulus = t**32
    def series(entry):
        return P([residue(x) + residue(y)*a for x, y in entry['t_coefficients'][:32]])
    alpha = series(actual[0])
    value = P.one()
    for (row_id, exponent), entry in zip(selected, actual[1:]):
        ratio = series(entry)*alpha.inverse_mod(modulus) % modulus
        ratio /= ratio[0]
        value = value*pow(ratio, exponent, modulus) % modulus
    # Direct log derivative is additive, kills seventh powers, and detects the
    # tame-character coordinates without applying the existing projector.
    logarithmic = t*value.derivative()*value.inverse_mod(modulus) % modulus
    depths = [1,13,19,25,31]
    direct = [[int(c) for c in logarithmic[n].polynomial().padded_list(2)] for n in depths]
    assert direct == [[0,0]]*5
    # Verify private degree-one primes, and norm valuation exactly one.
    marked = json.loads((HERE / 'fricke_seed_marked_field.json').read_text())
    basis = [[Fraction(c) for c in row] for row in json.loads(basis_path.read_bytes())]
    tower_fields = [[Fraction(c) for c in marked['base_polynomial']],
                    [[Fraction(c) for c in row] for row in marked['cubic_over_KH']],
                    [[Fraction(c) for c in row] for row in marked['quadratic_over_KH']]]
    witnesses = []
    for mark, target, linear_residue, norm_multiple in [
            ((367,162,39,223), 3, 49, 112),
            ((1373,897,536,369), 2, 719, 1191)]:
        p = mark[0]
        lift_mark(mark, *tower_fields, 1)  # verifies each simple tower root
        values = basis_values(basis, mark, p)
        residues = [sum(sign*values[i] for i, sign in hit['basis_terms']) % p for hit in hits]
        assert [i for i, x in enumerate(residues) if x == 0] == [target]
        pari.allocatemem(100_000_000, 700_000_000, silent=True)
        _, norm, linear, _ = norm_records(marked, basis, [hits[target]['basis_terms']])[0]
        assert int(linear % p) == linear_residue
        assert int(norm % (p*p)) == norm_multiple*p
        exponent = dict(selected)[target]
        witnesses.append({'mark': list(mark), 'private_row': target,
                          'norm_mod_p2': norm_multiple*p, 'linear_mod_p': linear_residue,
                          'product_valuation': exponent})

    return {'schema':1,
            'local_certificate_sha256':sha256(local_bytes).hexdigest(),
            'relations_sha256':sha256(relations_bytes).hexdigest(),
            'basis_sha256':local['basis_sha256'],
            'field':'F_7', 'eligible_relation_rows':[r['row'] for r in rows],
            'kernel_dimension':7,'projective_vectors':total,
            'minimum_support':minimum,'minimizers':winners,'private_valuation_witnesses':witnesses,
            'private_support_histogram':private_support_histogram,
            'direct_product_check':{'winner':selected,'depths':depths,'coefficients':direct}}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('basis',type=Path)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    output=json.dumps(compute(args.basis),sort_keys=True,separators=(',',':'))+'\n'
    if args.check:
        if output != Path(__file__).with_suffix('.json').read_text():
            raise SystemExit('Local product certificate differs from replay')
        print('Local product certificate verified')
    else: print(output,end='')


if __name__=='__main__': main()
