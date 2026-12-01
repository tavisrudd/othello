"""Descend the two signed Miller divisors to the prime field in the untwisted equation."""

import argparse
import hashlib
import json
from itertools import combinations
from pathlib import Path

import numpy as np
from sage.all import GF, PolynomialRing

HERE = Path(__file__).resolve().parent
PREFIX = 'fricke_seed_toric_'
Q = 349
PAIRS = list(combinations(range(48), 2))


def conjugate(x):
    return (x[0], -x[1] % Q)


def jet_key(line):
    return tuple(line['target_j']), tuple(line['derivative'])


def descent(values, nodes, blocks, jets):
    # Each signed block is stored on its positive sheet, ordered by line index.
    # Conjugation permutes blocks, acts on y and may reverse that line ordering.
    pair_index = {pair: n for n, pair in enumerate(PAIRS)}
    places = []
    full = np.arange(2 * values[..., 0].size).reshape(values.shape[:-1] + (2,))
    permutation = np.empty_like(full)
    for n, midpoint in enumerate(nodes):
        nn = nodes.index(list(conjugate(midpoint)))
        line_index = {jet_key(line): i for i, line in enumerate(jets[nn])}
        line_perm = [line_index[tuple(conjugate(x) for x in jet_key(line))] for line in jets[n]]
        assert len(set(line_perm)) == 48
        directed = [(line_perm[i], line_perm[j]) for i, j in PAIRS]
        pair_perm = np.array([pair_index[tuple(sorted(pair))] for pair in directed])
        order_sign = np.array([a < b for a, b in directed])
        times = [tuple(t) for t, _ in blocks[nn]]
        assert len(set(times)) == 12
        for b, (t, y) in enumerate(blocks[n]):
            bb = times.index(conjugate(t))
            yy = tuple(blocks[nn][bb][1])
            ysign = yy == conjugate(y)
            assert ysign or yy == tuple(-x % Q for x in conjugate(y))
            same = order_sign == ysign
            for s in (0, 1):
                permutation[n, b, :, s] = full[nn, bb, pair_perm, np.where(same, s, 1-s)]
            assert np.array_equal(values[n, b], values[nn, bb, pair_perm] * np.where(same, 1, -1)[:, None])
            if n == nn and b == bb:
                fixed = np.flatnonzero(permutation[n, b, :, 0] == full[n, b, :, 0])
                places.append({'t': t[0], 'node': n, 'block': b, 'rational_points': 2*len(fixed),
                               'first_positive_rational_pair_index': int(fixed[0]) if len(fixed) else None})
    action = permutation.ravel()
    ids = full.ravel()
    assert np.array_equal(action[action], ids)
    signed = np.stack([values, -values], axis=-2).reshape(-1, 2)
    assert np.array_equal(signed[action], signed)
    fixed = action == ids
    degree_two = action > ids
    profiles = []
    for v in signed.T:
        nonzero = v != 0
        a = int((fixed & nonzero).sum())
        b = int((degree_two & nonzero).sum())
        assert a + 2*b == int(nonzero.sum())
        profiles.append([a, b])
    return {'rational_sheets': int(fixed.sum()), 'quadratic_places': int(degree_two.sum()),
            'support_places_by_degree_1_2': profiles,
            'rational_t_fibres': sorted(places, key=lambda row: row['t'])}


def cm_control(cm, transport, geometry):
    prime = GF(Q)
    K = prime.extension(PolynomialRing(prime, 'X')(transport['base_modulus']), 'a')
    positive, negative = [K(row['t']) for row in cm['cm_vertices']]
    assert positive.minpoly().degree() == negative.minpoly().degree() == 6
    for source in geometry['rational_t_fibres']:
        if not source['rational_points']:
            continue
        a = source['t']
        for other in geometry['rational_t_fibres']:
            b = other['t']
            if a == b:
                continue
            value = ((positive - a)*(negative - b)) / ((positive - b)*(negative - a))
            residue = value**((K.order() - 1)//7)
            if residue == 1:
                continue
            quadratic_norm = value**(1 + Q**2 + Q**4)
            assert quadratic_norm**(Q**2) == quadratic_norm
            assert quadratic_norm**((Q**2 - 1)//7) == residue and residue**7 == 1
            return {'zero_fibre_t': a, 'pole_fibre_t': b, 'split_point_node': source['node'],
                    'split_point_block': source['block'],
                    'split_point_positive_pair': list(PAIRS[source['first_positive_rational_pair_index']]),
                    'function_degree': 2256, 'residue_order': 7,
                    'residue_ascending': list(map(int, residue.polynomial().padded_list(6)))}
    raise ValueError('No nontrivial nodal control with a split point')


def terminal_bridge_control(control):
    p = control['field']
    # H=3O; replace the final representative H by H+div(y-8).
    # The preceding addition witness must consequently be divided by y-8.
    f_plus, f_minus = control['function_values']
    h_plus, h_minus = [control[name][1] - 8 for name in ('plus', 'minus')]
    symbol = lambda v: pow(v % p, (p - 1)//7, p)
    total = f_plus * pow(f_minus, -1, p)
    bridge = h_plus * pow(h_minus, -1, p)
    before = symbol(total * pow(bridge, -1, p))
    assert before == 1 and before*symbol(bridge) % p == control['residue']
    return {'terminal_equation': 'y-8', 'before_bridge': before, 'bridge': symbol(bridge),
            'with_bridge': control['residue']}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--array', required=True, type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    keys = ['miller_short_divisor', 'transport', 'marking_formula', 'node_jets',
            'cm_coordinates', 'cm_transport', 'miller_carry']
    raw_inputs = {key: (HERE / (PREFIX + key + '.json')).read_bytes() for key in keys}
    short, transport, model, branches, cm, cm_fields, carry = (json.loads(raw_inputs[k]) for k in keys)
    values = np.load(args.array, allow_pickle=False)
    assert values.dtype.str == '<i8' and list(values.shape) == short['array_shape']
    assert hashlib.sha256(values.tobytes()).hexdigest() == short['array_sha256']
    geometry = descent(values, transport['nodes'], model['positive_signed_block_t_y_by_transport_midpoint'],
                       branches['rows_by_transport_node_and_slope'])
    data = {'field': Q, 'source_array_sha256': short['array_sha256'], 'untwisted_divisor_descent': geometry,
            'bounded_nodal_control': cm_control(cm, cm_fields, geometry),
            'terminal_bridge_control': terminal_bridge_control(carry['elliptic_carry_control']),
            'input_sha256': {PREFIX + key + '.json': hashlib.sha256(raw).hexdigest() for key, raw in raw_inputs.items()}}
    raw = (json.dumps(data, indent=2, sort_keys=True) + '\n').encode()
    path = Path(__file__).with_suffix('.json')
    if args.check:
        if path.read_bytes() != raw:
            raise ValueError('Prime-field descent or nodal control differs from replay')
        print('Prime-field node descent and bounded marked function verified')
    else:
        path.write_bytes(raw)


if __name__ == '__main__':
    main()
