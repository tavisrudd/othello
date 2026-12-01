"""Construct smaller exact Miller divisors with the mixed Hecke annihilator."""

import argparse
from collections import defaultdict
from functools import cache
from hashlib import sha256
import json
from math import prod
from pathlib import Path

import numpy as np
from sage.all import GF, PolynomialRing, identity_matrix, matrix

from fricke_seed_toric_dyadic import checkerboard_pairs
from fricke_seed_toric_miller_divisor import (
    CHARACTERISTIC, HERE, P, SHAPE, STEM, SignedTransport, block_basis, check_bound,
    check_mod7_eigenvalues, divisor_profile, horner_hecke, integral_lift, max_abs, read,
    residual_coordinates, tame_columns,
)
from fricke_seed_toric_separator import Symbols
from fricke_seed_toric_sparse_annihilator import COEFFICIENTS, OPERATORS, cyclic_expansion, degree_bound
from fricke_seed_toric_transport import verify_compositions


ORDERS = (('3', '5', '19'), ('19', '5', '3'))


def characteristic_check(prime, factors):
    """Check the baseline characteristic polynomial and the sparse relation together."""
    field = GF(prime)
    ring = PolynomialRing(field, 'x')
    root = int(field(3).sqrt())
    expected = prod(ring(row['ascending'])**row['multiplicity'] for row in factors)
    characteristic = ring.one()
    summands = (Symbols(prime, root), Symbols(prime, prime-root))
    shared_tame_matrix = cache(summands[0].tame_matrix)
    for symbols in summands:
        symbols.tame_matrix = shared_tame_matrix
        projection, pivots = symbols.quotient()
        operators = [symbols.hecke(ell, projection, pivots) for ell in OPERATORS]
        assert all(operator.nrows() == operator.ncols() == 92 for operator in operators)
        for i, left in enumerate(operators):
            assert all(left*right == right*left for right in operators[:i])
        characteristic *= ring(operators[0].charpoly().list())
        powers = []
        for axis, operator in enumerate(operators):
            sequence = [identity_matrix(field, 92)]
            for _ in range(max(row[axis] for row in COEFFICIENTS)):
                sequence.append(sequence[-1]*operator)
            powers.append(sequence)
        a, b, c = powers
        sparse = sum((k*(a[i]*b[j]*c[l]) for i, j, l, k in COEFFICIENTS),
                     matrix(field, 92))
        assert sparse.is_zero()
        symbols.operator.cache_clear()
    assert characteristic == expected and characteristic.degree() == 184
    return list(map(int, characteristic.list()))


def check_annihilator(sparse, baseline):
    assert tuple(sparse['operators']) == OPERATORS
    assert tuple(map(tuple, sparse['monomial_coefficients'])) == COEFFICIENTS
    assert len({row[:3] for row in COEFFICIENTS}) == len(COEFFICIENTS) == 33
    assert all(k and l % 2 == 0 for _, _, l, k in COEFFICIENTS)
    square = defaultdict(int)
    for i, j, l, k in COEFFICIENTS:
        for a, b, c, d in COEFFICIENTS:
            square[i+a, j+b, l+c] += k*d
    words = [word for word, coefficient in square.items() if coefficient]
    bound = max(184*degree_bound(word) for word in words)
    assert bound == sparse['maximum_absolute_trace_moment_bound']
    assert len(words) == sparse['trace_moments']
    assert prod(sparse['crt_primes']) == sparse['crt_modulus'] > 2*bound
    assert sparse['trace_of_square'] == 0
    assert sparse['monomial_degree_bound'] == sum(
        abs(k)*degree_bound((i, j, l)) for i, j, l, k in COEFFICIENTS)
    cyclic, bound = cyclic_expansion()
    assert tuple(map(tuple, sparse['cyclic_coefficients'])) == tuple(cyclic)
    assert sparse['cyclic_degree_bound'] == bound
    scalar = sum(k*(-1)**i*(-3)**j*3**(l//2) for i, j, l, k in COEFFICIENTS)
    assert scalar == sparse['target_scalar'] == 96
    assert scalar % CHARACTERISTIC == sparse['target_scalar_mod_7'] != 0
    prime = sparse['crt_primes'][0]
    characteristic = characteristic_check(prime, baseline['characteristic_factors'])
    return scalar, {'prime': prime, 'dimension': len(characteristic)-1,
                    'coefficient_sha256_uint16_little_endian': sha256(
                        np.asarray(characteristic, dtype='<u2').tobytes()).hexdigest(),
                    'sparse_operator_zero_on_both_92_dimensional_summands': True}


def apply_sparse(transport, lift, order):
    """Evaluate the sparse polynomial by nested integer Horner recurrences."""
    axes = tuple(ORDERS[0].index(operator) for operator in order)
    largest_bound = 0
    applications = {operator: 0 for operator in order}

    def bounded(bound):
        nonlocal largest_bound
        check_bound(bound)
        largest_bound = max(largest_bound, bound)

    def evaluate(terms, depth):
        if depth == len(order):
            (term,) = terms
            k = term[-1]
            bounded(abs(k)*max_abs(lift))
            return k*lift
        by_degree = defaultdict(list)
        for row in terms:
            by_degree[row[axes[depth]]].append(row)
        degree = max(by_degree)
        values = evaluate(by_degree[degree], depth+1)
        operator = order[depth]
        for exponent in range(degree-1, -1, -1):
            bounded(transport.in_degrees[operator]*max_abs(values))
            values = transport.apply(operator, values)
            applications[operator] += 1
            if exponent in by_degree:
                lower = evaluate(by_degree[exponent], depth+1)
                bounded(max_abs(values)+max_abs(lower))
                values += lower
        return values

    values = evaluate(COEFFICIENTS, 0)
    return values, {'operator_applications': applications, 'peak_absolute_bound': largest_bound}


def profile(values, baseline_values, baseline):
    record = divisor_profile(values)
    gcd = int(np.gcd.reduce(values.ravel()))
    baseline_gcd = int(np.gcd.reduce(baseline_values.ravel()))
    assert gcd > 0 and gcd % CHARACTERISTIC and baseline_gcd > 0 and baseline_gcd % CHARACTERISTIC
    degree = record['positive_divisor_degree']
    assert degree % gcd == 0
    baseline_degree = baseline['positive_divisor_degree']
    assert baseline_degree % baseline_gcd == 0
    assert degree < baseline_degree
    record.update({
        'coefficient_gcd': gcd,
        'primitive_array_positive_degree': degree//gcd,
        'baseline_positive_degree': baseline_degree,
        'baseline_coefficient_gcd': baseline_gcd,
        'baseline_primitive_array_positive_degree': baseline_degree//baseline_gcd,
        'baseline_maximum_absolute_coefficient': baseline['maximum_absolute_coefficient'],
        'baseline_to_short_degree_floor_ratio': baseline_degree//degree,
    })
    return record


def compute():
    names = ('annihilator', 'dyadic', 'evaluation_curve', 'hecke_vector', 'miller_divisor',
             'sparse_annihilator', 'transport', 'transport_19', 'type')
    inputs = {name: read(name) for name in names}
    annihilator, dyadic, curve, eigenvector, baseline, sparse, brandt, extra, type47 = (
        inputs[name][0] for name in names)
    hashes = {STEM+name+'.json': inputs[name][1] for name in names}
    for previous_hashes in (baseline['input_sha256'], sparse['input_sha256']):
        for name, digest in previous_hashes.items():
            assert hashes[name] == digest
    scalar, characteristic = check_annihilator(sparse, annihilator)
    operators = dict(brandt['operators'], **extra['operators'])
    assert set(operators) == set(ORDERS[0]) | {'F'}
    verify_compositions(operators)

    pairs = checkerboard_pairs()
    blocks = dyadic['projector_signed_blocks']
    basis = block_basis(pairs, blocks)
    residual = residual_coordinates(eigenvector, operators, basis, HERE/(STEM+'dyadic.json'),
                                    HERE/(STEM+'type.json'))
    assert sha256(residual.astype(np.uint8).tobytes()).hexdigest() == (
        baseline['normalized_residual_array_sha256_uint8_row_major'])
    transport = SignedTransport(operators, pairs, blocks, basis)
    check_mod7_eigenvalues(transport, residual)

    columns, pivots = tame_columns(type47)
    lift, bound = integral_lift(residual, columns, pivots)
    assert bound == baseline['checks']['coefficient_bound_before_F']
    check_bound(2*max_abs(lift))
    lift -= transport.apply('F', lift)
    assert np.array_equal(transport.apply('F', lift), -lift)
    assert np.array_equal(lift % CHARACTERISTIC, 2*P*residual % CHARACTERISTIC)
    values, first = apply_sparse(transport, lift, ORDERS[0])
    independently, second = apply_sparse(transport, lift, ORDERS[1])
    assert np.array_equal(values, independently)

    norm_factor = curve['degree_from_normalization']
    assert norm_factor == baseline['norm_factor'] == 32
    norm_bound = norm_factor*max_abs(values)
    check_bound(norm_bound)
    values *= norm_factor
    assert np.array_equal(transport.apply('F', values), -values)
    scale = (2*P*scalar*norm_factor) % CHARACTERISTIC
    assert scale and np.array_equal(values % CHARACTERISTIC, scale*residual % CHARACTERISTIC)
    ratio = scale * pow(baseline['eigenvector_multiplier_mod_7'], -1, CHARACTERISTIC) % CHARACTERISTIC
    baseline_values, _ = horner_hecke(annihilator['annihilator_ascending'], '3', lift, transport)
    check_bound(norm_factor*max_abs(baseline_values))
    baseline_values = np.ascontiguousarray(norm_factor*baseline_values, dtype='<i8')
    assert sha256(baseline_values.tobytes()).hexdigest() == baseline['array_sha256']
    assert np.array_equal(values % CHARACTERISTIC, ratio*(baseline_values % CHARACTERISTIC)
                          % CHARACTERISTIC)
    flat = values.reshape(SHAPE[0], -1, SHAPE[-1])
    for source, mask in transport.frobenius_fixed:
        assert not np.any(flat[source, mask])
    values = np.ascontiguousarray(values, dtype='<i8')

    components = {}
    for i, name in enumerate(('rational', 'sqrt3')):
        components[name] = profile(values[..., i], baseline_values[..., i],
                                   baseline['components'][name])
    spots = ((0, 0, 0), (0, 7, 91), (14, 5, 564), (28, 11, 1127))
    record = {
        'schema': 1,
        'input_sha256': hashes,
        'axes': baseline['axes'],
        'array_shape': SHAPE,
        'array_format_for_sha256': baseline['array_format_for_sha256'],
        'array_sha256': sha256(values.tobytes()).hexdigest(),
        'array_bytes': values.nbytes,
        'normalization_sign': baseline['normalization_sign'],
        'normalization_quotient_genus': baseline['normalization_quotient_genus'],
        'norm_factor': norm_factor,
        'eigenvector_multiplier_mod_7': scale,
        'baseline_array_multiplier_mod_7': ratio,
        'hecke_value_at_target': scalar,
        'hecke_terms': len(COEFFICIENTS),
        'characteristic_polynomial_check': characteristic,
        'checks': {'projective_hecke_compositions_checked': True,
                   'coordinatewise_congruence_checked_entries': values.size,
                   'traversal_order': [{**details, 'outer_to_inner': list(order)}
                                       for details, order in zip((first, second), ORDERS)],
                   'traversal_orders_agree_exactly': True,
                   'baseline_array_hash_reproduced': True,
                   'final_coefficient_bound': norm_bound},
        'coefficient_spots': [{'position': position, 'short': list(map(int, values[position])),
                               'baseline': list(map(int, baseline_values[position]))}
                              for position in spots],
        'components': components,
        'primitive_degree_convention': 'coefficientwise quotient by the gcd; the normed array is principal',
    }
    return record, values


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--dump', metavar='PATH', type=Path,
                        help='write the exact principal coefficient array to a NumPy file')
    args = parser.parse_args()
    certificate, values = compute()
    raw = (json.dumps(certificate, indent=2, sort_keys=True)+'\n').encode()
    path = Path(__file__).with_suffix('.json')
    if args.check:
        if raw != path.read_bytes():
            raise ValueError('Replay differs from the stored short Miller divisor certificate')
        print('Short Miller divisor certificate verified')
    else:
        path.write_bytes(raw)
    if args.dump:
        with args.dump.open('wb') as output:
            np.save(output, values, allow_pickle=False)


if __name__ == '__main__':
    main()
