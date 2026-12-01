"""Construct exact principal node divisors on the signed Miller curve."""

import argparse
import base64
from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path

import numpy as np

from fricke_seed_toric_dyadic import checkerboard_pairs, marked_type_action
from fricke_seed_toric_hecke_kernel import (
    BrandtBlock, DYADIC_INDEX, DYADIC_PAIRS, TameAction, action, dyadic_action,
    dyadic_spaces, reduction_16_to_8, section, type_projector,
)


HERE = Path(__file__).resolve().parent
P = 47
CHARACTERISTIC = 7
PAIRS = tuple(combinations(range(P+1), 2))
PAIR_INDEX = {pair: i for i, pair in enumerate(PAIRS)}
SHAPE = (29, 12, len(PAIRS), 2)
INT64_MAX = int(np.iinfo(np.int64).max)
STEM = 'fricke_seed_toric_'


def read(suffix):
    raw = (HERE / (STEM + suffix + '.json')).read_bytes()
    return json.loads(raw), sha256(raw).hexdigest()


def max_abs(values):
    return int(np.abs(values).max())


def check_bound(bound):
    if bound > INT64_MAX:
        raise OverflowError(f'certified integer bound {bound} exceeds signed int64')


def block_basis(pairs, blocks):
    """Express each integral signed block in the stored eigenvector chart."""
    def coordinates(line):
        x, y = line
        if y % 2:
            index = x * pow(y, -1, 16) % 16
        else:
            index = 16 + (y * pow(x, -1, 16) % 16)//2
        return reduction_16_to_8(index)

    result = np.zeros((48, 12), dtype=np.int64)
    for column, entries in enumerate(blocks):
        for index, sign in entries:
            first, second = pairs[index]
            i, a = coordinates(first)
            j, b = coordinates(second)
            orientation = 1 if i < j else -1
            row = DYADIC_INDEX[min(i, j), max(i, j)]
            assert not result[row].any()
            result[row, column] = sign*a*b*orientation
    assert np.array_equal(result.T @ result, 4*np.eye(12, dtype=np.int64))
    assert np.count_nonzero(result) == 48
    return result


def residual_coordinates(source, operators, chart, dyadic_path, tame_path):
    row, = [row for row in source['blocks'] if row['matches_dyadic_type']]
    dyadic = dyadic_spaces(CHARACTERISTIC)[tuple(row['dyadic_signs'])]
    assert np.array_equal(type_projector(dyadic_path, CHARACTERISTIC),
                          chart @ chart.T * pow(4, -1, CHARACTERISTIC) % CHARACTERISTIC)
    assert np.array_equal(chart @ chart.T @ dyadic.basis % CHARACTERISTIC,
                          4*dyadic.basis % CHARACTERISTIC)
    tame = TameAction(tame_path, CHARACTERISTIC, None)
    block = BrandtBlock(operators, dyadic, tame, CHARACTERISTIC)
    entry = row['residual_eigenvector']
    assert entry['joint_nullity'] == 1 and block.dimension == 2*row['dimension'] == 16008
    raw = base64.b64decode(entry['vector'], validate=True)
    vector = np.frombuffer(raw, dtype=np.uint8).astype(np.int64)
    assert len(vector) == block.dimension and int(vector.max()) < CHARACTERISTIC
    full = np.stack([array for _, array in block.marked_coefficients(vector)])
    first = tuple(np.argwhere(np.any(full, axis=-1))[0])
    midpoint, row, pair = first
    record = entry['first_nonzero_full_coefficient']
    assert int(midpoint) == record['midpoint_index']
    assert DYADIC_PAIRS[row] == tuple(record['dyadic_pair_indices'])
    assert PAIRS[pair] == tuple(record['tame_pair'])
    assert tuple(full[first]) == tuple(record['value_in_basis_1_sqrt3']) == (1, 0)
    result = np.einsum('ab,nacd->nbcd', chart, full)*pow(4, -1, CHARACTERISTIC) % CHARACTERISTIC
    assert result.shape == SHAPE
    assert np.array_equal(np.einsum('ab,nbcd->nacd', chart, result) % CHARACTERISTIC, full)
    return result


def tame_columns(data):
    assert data['rank_per_type'] == 46
    assert data['exponent_for_displayed_column'] == 1
    assert data['positive_negative_embedding_exponents'] == [5, 1]
    numerator = {}
    for record in data['orbit_rows']:
        a, b = record['numerator']
        for unit in range(1, P):
            pair = tuple(line*unit % P if line != P else P for line in record['pair'])
            assert numerator.setdefault(pair, (a, -b)) == (a, -b)
    assert len(numerator) == P*(P+1) == data['denominator']
    assert all(numerator[y, x] == (-a, -b) for (x, y), (a, b) in numerator.items())
    columns = []
    for i in range(P-1):
        a, b, c, d = section((P, i))
        inverse = action((d, -b, -c, a), P)
        columns.append([numerator[inverse[x], inverse[y]] for x, y in PAIRS])
    result = np.asarray(columns, dtype=np.int64).transpose(1, 0, 2)
    pivots = np.array([PAIR_INDEX[i, P] for i in range(P)])
    expected = np.ones((P, P-1), dtype=np.int64)
    expected[:P-1] -= P*np.eye(P-1, dtype=np.int64)
    assert np.array_equal(result[pivots, :, 0], expected)
    assert not np.any(result[pivots, :, 1])
    return result, pivots


def integral_lift(residual, columns, pivots):
    # At ordered (infinity, j) the jth column equals 46 and all others
    # equal -1. Differences of these pivot values recover its numerator.
    reference_values = residual[..., pivots[-1:], :]
    differences = reference_values - residual[..., pivots[:-1], :]
    weights = (differences + 3) % CHARACTERISTIC - 3
    a, b = columns.transpose(2, 0, 1)
    u, v = weights.transpose(3, 0, 1, 2)
    bound = (P-1)*3*(max_abs(a)+3*max_abs(b))
    check_bound(bound)
    lift = np.stack((u @ a.T + 3*(v @ b.T), u @ b.T + v @ a.T), axis=-1)
    assert max_abs(lift) <= bound
    assert np.array_equal(lift % CHARACTERISTIC, P*residual % CHARACTERISTIC)
    return lift, bound


class SignedTransport:
    def __init__(self, operators, pairs, blocks, chart):
        self.edges = {}
        self.in_degrees = {}

        @cache
        def marking(matrix2, matrix47):
            dyadic = marked_type_action(matrix2, pairs, blocks)
            dyadic_index, dyadic_signs = np.asarray(dyadic, dtype=np.int64).T
            permutation = np.zeros((12, 12), dtype=np.int64)
            permutation[dyadic_index, np.arange(12)] = dyadic_signs
            assert np.array_equal(dyadic_action(matrix2) @ chart, chart @ permutation)
            permutation47 = action(matrix47, P)
            odd_index, signs = [], []
            for x, y in PAIRS:
                a, b = permutation47[x], permutation47[y]
                odd_index.append(PAIR_INDEX[min(a, b), max(a, b)])
                signs.append(1 if a < b else -1)
            assert len(set(odd_index)) == len(PAIRS)
            order = dyadic_index[:, None]*len(PAIRS) + np.array(odd_index)[None, :]
            orientation = dyadic_signs[:, None]*np.array(signs, dtype=np.int8)[None, :]
            return order.ravel().astype(np.int16), orientation.reshape(-1, 1).astype(np.int8)

        for key, rows in operators.items():
            expected_degree = 1 if key == 'F' else int(key)+1
            assert len(rows) == SHAPE[0] and all(len(row) == expected_degree for row in rows)
            entries = []
            for source, row in enumerate(rows):
                for link in row:
                    indices, signs = marking(tuple(link['16']), tuple(link['47']))
                    entries.append((source, link['target'], indices, signs))
            in_degree = Counter(target for _, target, _, _ in entries)
            assert in_degree == {node: expected_degree for node in range(SHAPE[0])}
            self.edges[key] = entries
            self.in_degrees[key] = expected_degree
        assert SHAPE[1]*SHAPE[2] <= np.iinfo(np.int16).max + 1
        identity = np.arange(SHAPE[1]*SHAPE[2])
        self.frobenius_fixed = []
        for source, target, indices, signs in self.edges['F']:
            middle, end, reverse, reverse_signs = self.edges['F'][target]
            assert middle == target and end == source
            assert np.array_equal(reverse[indices], identity)
            assert np.all(signs*reverse_signs[indices] == 1)
            if target == source:
                self.frobenius_fixed.append((source, (indices == identity) & (signs[:, 0] == 1)))

    def apply(self, key, values):
        assert values.shape == SHAPE and values.dtype == np.int64
        check_bound(self.in_degrees[key]*max_abs(values))
        flat = values.reshape(SHAPE[0], -1, SHAPE[-1])
        output = np.zeros_like(flat)
        for source, target, indices, signs in self.edges[key]:
            output[target, indices] += signs*flat[source]
        return output.reshape(SHAPE)


def check_mod7_eigenvalues(transport, residual):
    expected_19 = np.stack((-3*residual[..., 1], -residual[..., 0]), axis=-1)
    for key, expected in {'3': -residual, '5': -3*residual, '19': expected_19,
                          'F': -residual}.items():
        assert np.array_equal(transport.apply(key, residual) % CHARACTERISTIC,
                              expected % CHARACTERISTIC)


def horner_hecke(polynomial, operator, source, transport):
    """Apply an integral polynomial and guard each signed operation."""
    source_max = max_abs(source)
    bound = abs(polynomial[-1])*source_max
    check_bound(bound)
    values = polynomial[-1]*source
    bounds = [bound]
    for coefficient in reversed(polynomial[:-1]):
        bound = transport.in_degrees[operator]*max_abs(values) + abs(coefficient)*source_max
        check_bound(bound)
        bounds.append(bound)
        values = transport.apply(operator, values) + coefficient*source
        assert max_abs(values) <= bound
    return values, bounds


def factored_hecke(factors, polynomial, lift, transport):
    """Independently evaluate the same operator as a product of its factors."""
    product = [1]
    values = lift
    for row in factors:
        factor = row['ascending']
        coefficients = [0]*(len(product)+len(factor)-1)
        for i, a in enumerate(product):
            for j, b in enumerate(factor):
                coefficients[i+j] += a*b
        product = coefficients
        values, _ = horner_hecke(factor, '3', values, transport)
    assert product == polynomial
    return values


def divisor_profile(values):
    """One coefficient is stored for two geometric sheets with opposite signs."""
    maximum = max_abs(values)
    support = int(np.count_nonzero(values))
    # Summing via Python integers keeps the degree exact beyond the i64 range.
    degree = sum(abs(int(value)) for value in values.flat)
    counts = np.count_nonzero(values, axis=(1, 2)).tolist()
    return {'nonzero_signed_coordinates': support, 'geometric_support': 2*support,
            'geometric_support_per_midpoint': [2*count for count in counts],
            'positive_divisor_degree': degree, 'negative_divisor_degree': degree,
            'maximum_absolute_coefficient': maximum}


def compute():
    names = ('annihilator', 'dyadic', 'evaluation_curve', 'hecke_vector',
             'transport', 'transport_19', 'type')
    inputs = {name: read(name) for name in names}
    annihilator, dyadic, curve, eigenvector, brandt, extra, type47 = (
        inputs[name][0] for name in names)
    hashes = {STEM+name+'.json': inputs[name][1] for name in names}
    assert brandt['q'] == 349 and len(brandt['nodes']) == SHAPE[0]
    assert extra['baseline_sha256'] == eigenvector['transport_sha256'] == inputs['transport'][1]
    assert eigenvector['transport_19_sha256'] == inputs['transport_19'][1]
    assert eigenvector['dyadic_type_sha256'] == inputs['dyadic'][1]
    assert eigenvector['projector_sha256'] == inputs['type'][1]
    assert eigenvector['coefficient_embedding'] == {'47_type_exponent': 5, 'sqrt3': None}
    assert eigenvector['prime'] == CHARACTERISTIC and eigenvector['residue_degree'] == 2
    for name, digest in annihilator['tame_input_sha256'].items():
        assert hashes[name] == digest
    operators = dict(brandt['operators'], **extra['operators'])
    assert set(operators) == {'3', '5', '19', 'F'}
    pairs = checkerboard_pairs()
    assert tuple(tuple(tuple(line) for line in pair)
                 for pair in dyadic['checkerboard_pairs_mod_8']) == tuple(pairs)
    blocks = dyadic['projector_signed_blocks']
    basis = block_basis(pairs, blocks)
    residual = residual_coordinates(eigenvector, operators, basis, HERE/(STEM+'dyadic.json'),
                                    HERE/(STEM+'type.json'))
    transport = SignedTransport(operators, pairs, blocks, basis)
    check_mod7_eigenvalues(transport, residual)

    columns, pivots = tame_columns(type47)
    lift, initial_bound = integral_lift(residual, columns, pivots)
    check_bound(2*max_abs(lift))
    lift -= transport.apply('F', lift)
    assert np.array_equal(transport.apply('F', lift), -lift)
    assert np.array_equal(lift % CHARACTERISTIC, 2*P*residual % CHARACTERISTIC)

    polynomial = annihilator['annihilator_ascending']
    assert len(polynomial) == annihilator['degree']+1 and polynomial[-1] == 1
    eigenvalue = sum(coefficient*(-1)**i for i, coefficient in enumerate(polynomial))
    assert eigenvalue == annihilator['annihilator_at_minus_one'] == 144
    values, bounds = horner_hecke(polynomial, '3', lift, transport)
    assert np.array_equal(values, factored_hecke(annihilator['characteristic_factors'],
                                                polynomial, lift, transport))
    pushforward_degree = curve['degree_from_normalization']
    assert curve['full_quotient']['index'] == 2*SHAPE[1]*SHAPE[2]
    assert curve['full_quotient']['genus'] == 2209 and pushforward_degree == 32
    norm_bound = pushforward_degree*max_abs(values)
    check_bound(norm_bound)
    values *= pushforward_degree
    assert np.array_equal(transport.apply('F', values), -values)
    flat = values.reshape(SHAPE[0], -1, SHAPE[-1])
    for source, mask in transport.frobenius_fixed:
        assert not np.any(flat[source, mask])
    fixed_count = 2*sum(int(np.count_nonzero(mask)) for _, mask in transport.frobenius_fixed)
    scale = 2*P*eigenvalue*pushforward_degree % CHARACTERISTIC
    assert scale and np.array_equal(values % CHARACTERISTIC, scale*residual % CHARACTERISTIC)
    values = np.ascontiguousarray(values, dtype='<i8')
    digest = sha256(values.tobytes()).hexdigest()
    cert = {
        'schema': 1,
        'input_sha256': hashes,
        'axes': ['midpoint in transport order', 'signed dyadic block in projector order',
                 'lexicographic pair of 47 lines, infinity = 47', 'basis (1, sqrt(3))'],
        'array_shape': SHAPE,
        'array_format_for_sha256': 'little-endian signed int64 in row-major order, no header',
        'array_sha256': digest,
        'array_bytes': values.nbytes,
        'normalization_sign': 'stored coefficient at the positive sheet; negate at the negative sheet',
        'normalization_quotient_genus': curve['full_quotient']['genus'],
        'norm_factor': pushforward_degree,
        'tame_lift_factor_mod_7': P % CHARACTERISTIC,
        'frobenius_antisymmetrization_factor_mod_7': 2,
        'eigenvector_multiplier_mod_7': scale,
        'hecke_operator': 'annihilator P(T3)',
        'hecke_degree': annihilator['degree'],
        'hecke_value_at_target': eigenvalue,
        'mod_7_eigen_equations_checked': ['T3=-1', 'T5=-3', 'T19=-sqrt(3)', 'F=-1'],
        'normalized_residual_array_sha256_uint8_row_major': sha256(
            residual.astype(np.uint8).tobytes()).hexdigest(),
        'geometric_frobenius_fixed_sheets': fixed_count,
        'checks': {'coefficient_bound_before_F': initial_bound, 'horner_bounds': bounds,
                   'final_coefficient_bound': norm_bound, 'degree_zero': True,
                   'factorized_hecke_agrees': True,
                   'coordinatewise_congruence_checked_entries': values.size},
        'components': {name: divisor_profile(values[..., i])
                       for i, name in enumerate(('rational', 'sqrt3'))},
    }
    return cert, values


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--dump', metavar='PATH', type=Path,
                        help='write the exact array to an untracked NumPy file')
    args = parser.parse_args()
    certificate, values = compute()
    raw = (json.dumps(certificate, indent=2, sort_keys=True)+'\n').encode()
    path = Path(__file__).with_suffix('.json')
    if args.check:
        if raw != path.read_bytes():
            raise ValueError('Replay differs from the stored Miller divisor certificate')
        print('Miller divisor certificate verified')
    else:
        path.write_bytes(raw)
    if args.dump:
        with args.dump.open('wb') as output:
            np.save(output, values, allow_pickle=False)


if __name__ == '__main__':
    main()
