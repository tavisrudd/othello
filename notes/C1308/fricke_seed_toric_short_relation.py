"""Search for bivariate Hecke annihilators by exact trace pairings."""

import argparse
import json
from pathlib import Path

import numpy as np
from sage.all import GF, ZZ, diagonal_matrix, identity_matrix, matrix, prime_range

from fricke_seed_toric_separator import Symbols

DEGREE = 14


def exponents(bound):
    return [(n - j, j) for n in range(bound + 1) for j in range(n + 1)]


def powers(operator, field):
    power = identity_matrix(field, operator.nrows())
    entries = []
    for _ in range(2 * DEGREE + 1):
        entries.append(np.array(power, dtype=np.int64))
        power = power * operator
    return entries


def traces_at_prime(prime, monomials):
    traces = [0] * len(monomials)
    root = int(GF(prime)(3).sqrt())
    for embedding in (root, prime - root):
        symbols = Symbols(prime, embedding)
        projection, pivots = symbols.quotient()
        A, B = (symbols.hecke(ell, projection, pivots) for ell in (3, 5))
        assert A * B == B * A and A.nrows() == 92
        powers_a = powers(A, symbols.field)
        powers_b = powers(B, symbols.field)
        for i, (a, b) in enumerate(monomials):
            trace = int(np.sum(powers_a[a] * powers_b[b].T))
            traces[i] = (traces[i] + trace) % prime
        symbols.operator.cache_clear()
    return traces


def integral_traces():
    words = exponents(2 * DEGREE)
    residues = [0] * len(words)
    primes = []
    modulus = 1
    for raw in prime_range(65003, 68000):
        prime = int(raw)
        if pow(3, (prime - 1) // 2, prime) != 1:
            continue
        traces = traces_at_prime(prime, words)
        inverse = pow(modulus, -1, prime)
        residues = [r + modulus * ((s - r) * inverse % prime) for r, s in zip(residues, traces)]
        primes.append(prime)
        modulus *= prime
        if modulus > 2 * 184 * 6**(2 * DEGREE):
            break
    assert modulus > 2 * 184 * 6**(2 * DEGREE)
    exact = {word: r if 2*r < modulus else r-modulus for word, r in zip(words, residues)}
    assert all(abs(v) <= 184 * 4**a * 6**b for (a, b), v in exact.items())
    return exact, primes


def search_degree(degree, traces):
    terms = exponents(degree)
    gram = matrix(ZZ, [[traces[a+c, b+d] for c, d in terms] for a, b in terms])
    lattice = gram.right_kernel_matrix()
    result = {'degree': degree, 'kernel_rank': int(lattice.nrows())}
    target = [(-1)**a * (-3)**b for a, b in terms]

    def at_target(row):
        return sum(coefficient * eigenvalue for coefficient, eigenvalue in zip(row, target))

    if not any(at_target(row) % 7 for row in lattice.rows()):
        return result

    # Scale each coefficient by a bound on the degree of its correspondence.
    weights = [4**a * 6**b for a, b in terms]
    reduced = (lattice * diagonal_matrix(ZZ, weights)).LLL()
    candidates = []
    for row in reduced.rows():
        coefficients = [int(c) // w for c, w in zip(row, weights)]
        assert all(c == z*w for c, z, w in zip(row, coefficients, weights))
        if at_target(coefficients) % 7:
            candidates.append(coefficients)

    def path_bound(coefficients):
        return sum(abs(c) * w for c, w in zip(coefficients, weights))

    best = min(candidates, key=path_bound)
    if at_target(best) < 0:
        best = [-c for c in best]
    support = {(a, b): e for (a, b), e in zip(terms, best) if e}
    assert sum(e*f*traces[a+c, b+d] for (a, b), e in support.items()
               for (c, d), f in support.items()) == 0
    result.update({
        'coefficients': [list(word) + [coefficient] for word, coefficient in support.items()],
        'target_scalar': at_target(best),
        'correspondence_degree_bound': path_bound(best),
    })
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    traces, primes = integral_traces()
    results = [search_degree(degree, traces) for degree in range(2, DEGREE + 1)]
    data = {'degree_limit': DEGREE, 'crt_primes': primes, 'trials': results}
    raw = (json.dumps(data, sort_keys=True, indent=2) + '\n').encode()
    path = Path(__file__).with_suffix('.json')
    if args.check:
        if raw != path.read_bytes():
            raise ValueError('Short relation differs from replay')
        print('Short Hecke relation verified')
    else:
        path.write_bytes(raw)


if __name__ == '__main__':
    main()
