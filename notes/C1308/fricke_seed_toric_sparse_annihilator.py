"""Verify a short exact annihilator using three marked Hecke transports."""

import argparse
from collections import defaultdict
from functools import cache
from hashlib import sha256
from itertools import product
import json
from math import prod
from pathlib import Path

import numpy as np
from sage.all import GF, identity_matrix, matrix

from fricke_seed_toric_separator import Symbols


HERE = Path(__file__).resolve().parent
OPERATORS = (3, 5, 19)
PRIMES = (65003, 65027, 65029)
# Each row gives the exponents of T3, T5, T19, followed by the coefficient.
COEFFICIENTS = (
    (0, 0, 0, 1171), (1, 0, 0, -1759), (2, 0, 0, -1766), (0, 2, 0, 815),
    (3, 0, 0, 831), (1, 2, 0, -617), (4, 0, 0, 496), (0, 0, 2, -65),
    (2, 2, 0, -243), (5, 0, 0, -42), (0, 4, 0, -67), (1, 0, 2, 52),
    (3, 2, 0, 92), (6, 0, 0, -32), (1, 4, 0, 150), (2, 0, 2, 46),
    (4, 2, 0, -30), (0, 2, 2, -23), (7, 0, 0, -15), (2, 4, 0, 23),
    (3, 0, 2, 4), (5, 2, 0, 4), (0, 6, 0, 1), (1, 2, 2, -19),
    (8, 0, 0, -1), (3, 4, 0, -8), (4, 0, 2, -3), (6, 2, 0, 6),
    (0, 0, 4, 1), (1, 6, 0, -6), (2, 2, 2, 6), (9, 0, 0, 1), (4, 4, 0, -3),
)


def degree_bound(exponents):
    return prod((ell + 1)**degree for ell, degree in zip(OPERATORS, exponents))


@cache
def power_in_cyclic_basis(ell, exponent):
    """Expand T_ell^exponent in correspondences of cyclic ell-power kernels."""
    if not exponent:
        return {0: 1}
    result = defaultdict(int)
    for degree, coefficient in power_in_cyclic_basis(ell, exponent - 1).items():
        result[degree + 1] += coefficient
        if degree:
            backtracks = ell + 1 if degree == 1 else ell
            result[degree - 1] += backtracks * coefficient
    return dict(result)


def cyclic_expansion():
    coeffs = defaultdict(int)
    for a, b, c, coeff in COEFFICIENTS:
        powers = [power_in_cyclic_basis(ell, exponent).items()
                  for ell, exponent in zip(OPERATORS, (a, b, c))]
        for terms in product(*powers):
            exponents, contributions = zip(*terms)
            coeffs[exponents] += coeff * prod(contributions)
    rows = [(*exponents, coeff) for exponents, coeff in sorted(coeffs.items()) if coeff]
    degree = sum(abs(coeff) * prod((ell + 1) * ell**(k - 1) if k else 1
                                  for ell, k in zip(OPERATORS, (a, b, c)))
                 for a, b, c, coeff in rows)
    return rows, degree


def traces_at_prime(prime, words):
    residues = [0] * len(words)
    root = int(GF(prime)(3).sqrt())
    summands = (Symbols(prime, root), Symbols(prime, prime - root))
    # The two embeddings use the same tame matrices before specializing sqrt(3).
    shared_tame_matrix = cache(summands[0].tame_matrix)
    for symbols in summands:
        symbols.tame_matrix = shared_tame_matrix
        projection, pivots = symbols.quotient()
        operators = [symbols.hecke(ell, projection, pivots) for ell in OPERATORS]
        assert all(op.nrows() == 92 for op in operators)
        assert all(operators[i] * operators[j] == operators[j] * operators[i]
                   for i, j in ((0, 1), (0, 2), (1, 2)))
        powers = []
        for i, operator in enumerate(operators):
            current = identity_matrix(symbols.field, 92)
            entries = []
            for _ in range(1 + max(word[i] for word in words)):
                entries.append(current)
                current = current * operator
            powers.append(entries)
        A, B, C = powers
        # Check the same polynomial directly on this specialized summand.
        candidate = sum((coeff * (A[a] * B[b] * C[c]) for a, b, c, coeff in COEFFICIENTS),
                        matrix(symbols.field, 92))
        assert candidate.is_zero()
        a_arrays, b_arrays, c_arrays = ([np.array(p, dtype=np.int64) for p in terms] for terms in powers)

        @cache
        def partial(a, b):
            return (a_arrays[a] @ b_arrays[b]) % prime

        for i, (a, b, c) in enumerate(words):
            residues[i] = (residues[i] + int(np.sum(partial(a, b) * c_arrays[c].T))) % prime
        symbols.operator.cache_clear()
    return residues


def compute():
    square = defaultdict(int)
    for a, b, c, coeff in COEFFICIENTS:
        for x, y, z, other in COEFFICIENTS:
            square[a + x, b + y, c + z] += coeff * other
    words = sorted(word for word, coefficient in square.items() if coefficient)
    bounds = [184 * degree_bound(word) for word in words]
    residues = [0] * len(words)
    modulus = 1
    for prime in PRIMES:
        local = traces_at_prime(prime, words)
        inverse = pow(modulus, -1, prime)
        residues = [v + modulus * ((u - v) * inverse % prime) for v, u in zip(residues, local)]
        modulus *= prime
    assert modulus > 2 * max(bounds)
    traces = [r if 2 * r < modulus else r - modulus for r in residues]
    assert all(abs(trace) <= bound for trace, bound in zip(traces, bounds))
    # These Hecke operators commute and are self-adjoint on compact homology.
    # The trace of the square is a sum of real eigenvalue squares.
    trace_square = sum(square[word] * trace for word, trace in zip(words, traces))
    assert trace_square == 0

    # T3=-1, T5=-3, T19=-sqrt(3), and all T19 exponents are even.
    assert all(c % 2 == 0 for _, _, c, _ in COEFFICIENTS)
    target = sum(coeff * (-1)**a * (-3)**b * 3**(c // 2) for a, b, c, coeff in COEFFICIENTS)
    assert target % 7
    cyclic, cyclic_degree = cyclic_expansion()
    ordinary_degree = sum(abs(k) * degree_bound((a, b, c)) for a, b, c, k in COEFFICIENTS)
    inputs = ('fricke_seed_toric_dyadic.json', 'fricke_seed_toric_type.json')
    return {
        'operators': OPERATORS, 'monomial_coefficients': COEFFICIENTS,
        'cyclic_coefficients': cyclic, 'monomial_degree_bound': ordinary_degree,
        'cyclic_degree_bound': cyclic_degree,
        'target_scalar': target, 'target_scalar_mod_7': target % 7, 'trace_of_square': trace_square,
        'crt_primes': PRIMES, 'crt_modulus': modulus, 'trace_moments': len(words),
        'maximum_absolute_trace_moment_bound': max(bounds),
        'input_sha256': {name: sha256((HERE / name).read_bytes()).hexdigest() for name in inputs},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    raw = (json.dumps(compute(), sort_keys=True, indent=2) + '\n').encode()
    path = Path(__file__).with_suffix('.json')
    if args.check:
        if raw != path.read_bytes():
            raise ValueError('Sparse normalization annihilator differs from replay')
        print('Sparse normalization annihilator verified')
    else:
        path.write_bytes(raw)


if __name__ == '__main__':
    main()
