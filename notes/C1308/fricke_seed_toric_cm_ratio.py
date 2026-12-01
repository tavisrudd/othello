"""Check the unsigned quotient and a signed function ratio at the marked CM edge."""

import argparse
import hashlib
import json
from itertools import combinations
from pathlib import Path

from sage.all import GF, PolynomialRing

from fricke_seed_toric_evaluation_curve import S, T, U, checkerboard_pairs, curve_profile, marked_type_action
from fricke_seed_toric_type import action

HERE = Path(__file__).resolve().parent


def unsigned_profile(blocks):
    movements = {}
    for tag, matrix in [('S', S), ('U', U), ('T', T)]:
        dyadic = marked_type_action(matrix, checkerboard_pairs(), blocks)

        def move(mark, matrix=matrix, dyadic=dyadic):
            block, (x, y) = mark
            unordered = tuple(sorted((action(matrix, x), action(matrix, y))))
            return dyadic[block][0], unordered

        movements[tag] = move
    markings = [(block, pair) for block in range(12) for pair in combinations(range(48), 2)]
    return curve_profile(markings, movements)


def compute():
    names = ['fricke_seed_toric_cm_coordinates.json', 'fricke_seed_toric_cm_transport.json',
             'fricke_seed_toric_dyadic.json', 'fricke_seed_toric_evaluation_curve.json']
    sources = {name: (HERE / name).read_bytes() for name in names}
    cm, transport, dyadic, signed = [json.loads(raw) for raw in sources.values()]
    profile = unsigned_profile(dyadic['projector_signed_blocks'])
    genus = signed['full_quotient']['genus']
    branch_degree = (2 * genus - 2) - 2 * (2 * profile['genus'] - 2)
    prime = GF(349)
    field = prime.extension(PolynomialRing(prime, 'X')(transport['base_modulus']), 'a')
    plus, minus = [field(row['v']) for row in cm['cm_vertices']]
    exponent = (field.order() - 1) // 7

    def value(v):
        assert v != 1 and v != -1
        return (1 + v) / (1 - v)

    ratio = value(plus) / value(minus)
    residue = ratio**exponent
    assert value(-plus) / value(-minus) == 1 / ratio
    assert residue**7 == 1
    assert residue == (ratio**(1 + 349**2 + 349**4))**((349**2 - 1) // 7)
    return {
        'unsigned_profile': profile, 'branch_degree': branch_degree,
        'prym_dimension': genus - profile['genus'],
        'control_function': '(1+v)/(1-v)', 'ratio': list(map(int, ratio.polynomial().padded_list(6))),
        'residue': list(map(int, residue.polynomial().padded_list(6))),
        'residue_order': int(residue.multiplicative_order()),
        'inputs_sha256': {name: hashlib.sha256(raw).hexdigest() for name, raw in sources.items()},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    raw = (json.dumps(compute(), indent=2, sort_keys=True) + '\n').encode()
    path = Path(__file__).with_suffix('.json')
    if args.check:
        if raw != path.read_bytes():
            raise ValueError('Unsigned quotient or CM function ratio differs from replay')
        print('Unsigned quotient and signed control function verified')
    else:
        path.write_bytes(raw)


if __name__ == '__main__':
    main()
