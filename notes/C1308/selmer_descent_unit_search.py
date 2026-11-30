"""Sieve norms of sums of units from the two proper intermediate fields."""

import json
from itertools import combinations, product

import numpy as np
from sage.all import EllipticCurve, set_random_seed

from selmer_descent_rows import HERE, Marking

PRIMES = (65731, 67033, 88607)
LIMIT = 10**35


def unit_codes(rank):
    for length in range(1, 4):
        for indices in combinations(range(rank), length):
            for signs in product((1, -1), repeat=length):
                yield tuple(sign*(i+1) for sign, i in zip(signs, indices))


def evaluated_pool(generators, roots, prime, codes):
    field = roots[0][0].parent()
    polynomials = [g.polynomial().change_ring(field) for g in generators]
    values = np.array([[int(f(x)) for line in roots for x in line] for f in polynomials],
                      dtype=np.int64)
    inverses = np.array([[pow(int(x), -1, prime) for x in row] for row in values])
    pool = []
    for code in codes:
        row = np.ones(48, dtype=np.int64)
        for index in code:
            table = values if index > 0 else inverses
            row = row * table[abs(index)-1] % prime
        pool.append(row)
    return np.array(pool)


def powers(p):
    n = 1
    while n <= LIMIT:
        yield n
        n *= p


def signed_norms(a, b, p):
    norms = np.ones(len(b), dtype=np.int64)
    for value, column in zip(a, b.T):
        norms = norms * (value + column) % p
    return norms


def search():
    set_random_seed(0)
    marking = Marking(EllipticCurve([0, -1, 0, -77, 289]))
    _, _, _, generators = marking.intermediate_data(collect_generators=True)
    codes = [list(unit_codes(len(group))) for group in generators]
    previous = json.loads((HERE / "selmer_descent_fields.json").read_text())
    pools = {}
    for case in previous["split_primes"]:
        p = case["p"]
        _, roots = marking.split_roots(p, case["torsion_basis_xy"])
        pools[p] = [evaluated_pool(group, roots, p, choices)
                    for group, choices in zip(generators, codes)]
    p, q, r = PRIMES
    masks = []
    for period, pool in zip((2, 3), pools[p]):
        values = pool.reshape(-1, 8, 6)
        assert np.all(values[:, :, period:] == values[:, :, :-period])
        masks.append(np.any(values[:, :, 1] != values[:, :, 0], axis=1))
    for prime in PRIMES:
        pools[prime] = [pool[mask] for pool, mask in zip(pools[prime], masks)]

    targets = {sign*a*b*c for a in powers(2) for b in powers(7) for c in powers(11)
               if a*b*c <= LIMIT for sign in (-1, 1)}
    residues = {}
    for n in targets:
        residues.setdefault((n % p, n % q), []).append(n % r)
    mask_p = np.zeros(p, dtype=bool)
    mask_q = np.zeros(q, dtype=bool)
    for i, j in residues:
        mask_p[i] = mask_q[j] = True

    tested = hits_two = hits_three = 0
    for i in range(len(pools[p][0])):
        for sign in (-1, 1):
            first = signed_norms(sign*pools[p][0][i], pools[p][1], p)
            tested += len(first)
            candidates = np.flatnonzero(mask_p[first])
            second = signed_norms(sign*pools[q][0][i], pools[q][1][candidates], q)
            for k in np.flatnonzero(mask_q[second]):
                j = candidates[k]
                remaining = residues.get((int(first[j]), int(second[k])))
                if remaining is None:
                    continue
                hits_two += 1
                third = signed_norms(sign*pools[r][0][i], pools[r][1][j:j+1], r)
                hits_three += int(int(third[0]) in remaining)
    assert hits_three == 0
    return {
        "fundamental_unit_counts": [len(group) for group in generators],
        "products_before_filter": [len(group) for group in codes],
        "products_after_filter": [int(mask.sum()) for mask in masks],
        "absolute_norm_limit": str(LIMIT),
        "signed_pairs": tested,
        "matches_after_two_primes": hits_two,
        "matches_after_three_primes": hits_three,
    }


if __name__ == "__main__":
    print(json.dumps(search(), indent=2))
