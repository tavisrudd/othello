"""Evaluate the marked Heegner edge after forgetting tame level, in characteristic 349."""

import argparse
import hashlib
import json
from pathlib import Path

from sage.all import GF, Gamma0, PolynomialRing
from sage.schemes.elliptic_curves.ell_finite_field import supersingular_j_polynomial

HERE = Path(__file__).resolve().parent
Q = 349


def input_certificate(name):
    raw = (HERE / name).read_bytes()
    return json.loads(raw), hashlib.sha256(raw).hexdigest()


def vector(value):
    return [int(a) for a in value.polynomial().padded_list(2)]


def midpoint_counts(prime, modulus):
    # P^1(Z/p^a) has disjoint charts (1,t) and (pt,1).
    lines = [(1, b) for b in range(modulus)] + [(a, 1) for a in range(0, modulus, prime)]

    def frobenius(line):
        a, b = line
        c, d = -Q * b, a
        if c % prime:
            return (1, d * pow(c, -1, modulus) % modulus)
        return (c * pow(d, -1, modulus) % modulus, 1)

    image = {line: frobenius(line) for line in lines}
    assert all(image[image[line]] == line for line in lines)
    pairs = [(a, b) for a in lines for b in lines if (a[0]*b[1] - a[1]*b[0]) % prime]
    return {
        'ordered_transverse': len(pairs),
        'fixed_by_F': sum((image[a], image[b]) == (a, b) for a, b in pairs),
        'fixed_by_F_swap': sum((image[a], image[b]) == (b, a) for a, b in pairs),
    }


def dyadic_new_space():
    # A parent pair at level eight has a 2-by-2 array of lifts to level sixteen.
    # Vanishing of the two end traces leaves the product of the two differences.
    parents = [(1, b) for b in range(8)] + [(a, 1) for a in range(0, 8, 2)]
    summands = [(a, b) for a in parents for b in parents
                if a < b and (a[0]*b[1] - a[1]*b[0]) % 2]
    return len(summands)


def compute():
    residue, residue_hash = input_certificate('fricke_seed_heegner_residue.json')
    chains, chain_hash = input_certificate('fricke_seed_heegner_chains.json')
    F = GF(Q)
    R = PolynomialRing(F, 'x')
    x = R.gen()
    row, = [r for r in residue['mod_349'] if r['sqrt77_residue'] == 135]
    plus, minus = R(row['plus_ascending']), R(row['minus_ascending'])
    K = F.extension(plus, 'j')
    left, right = chains['results']
    a = K(left['initial_j'])
    b = K(left['chain2'][0]['j'])
    assert a == K.gen() and b == K(right['initial_j'])**(Q**chains['adjacent_minus_frobenius_exponent'])
    assert plus(a) == minus(b) == 0
    for record, polynomial in [(left, plus), (right, minus)]:
        for name in ('chain2', 'chain47'):
            endpoint = K(record[name][-1]['j'])
            assert endpoint.minpoly().list() == polynomial.list()

    # Explicit embeddings fix node orientation consistently across both tests.
    k = F.extension(x**2 - 2, 't')
    t_in_K = min((x**2 - 2).change_ring(K).roots(multiplicities=False),
                 key=lambda z: tuple(int(c) for c in z.polynomial().padded_list(6)))

    def lift(value):
        return value.polynomial()(t_in_K)

    ss = R(supersingular_j_polynomial(Q, use_cache=False).list()).monic()
    assert ss.degree() == 29 and ss.is_squarefree() and ss(0) * ss(1728) != 0
    assert ss.gcd(plus * minus) == 1
    roots = ss.change_ring(k).roots(multiplicities=False)
    assert len(roots) == 29
    representatives = sorted((s for s in roots if vector(s) < vector(s**Q)), key=vector)
    rational_nodes = sorted(int(s.polynomial()[0]) for s in roots if s**Q == s)
    assert len(rational_nodes) + 2 * len(representatives) == 29
    m = sum((-Q)**i for i in range(6))
    assert m % 7 == 6 and m * 50 == -(Q**6 - 1) // 7
    pairs = []
    for s in representatives:
        conjugate = s**Q
        value = plus(s) * minus(conjugate) / (minus(s) * plus(conjugate))
        s6, c6 = lift(s), lift(conjugate)
        cross_ratio = (s6-a) * (c6-b) / ((s6-b) * (c6-a))
        assert value**(Q+1) == 1 and lift(value) == cross_ratio**m
        symbol = value**50
        assert symbol**7 == 1 and lift(symbol) == cross_ratio**(-(Q**6-1)//7)
        pairs.append({'s': vector(s), 'z': vector(value), 'z_to_50': vector(symbol)})
    M = 2**8 * 47**2
    group = Gamma0(M)
    index, cusps, genus = map(int, (group.index(), group.ncusps(), group.genus()))
    assert (index, cusps, genus) == (866304, 1152, 71617)
    marked_nodes = int(ss.degree()) * index
    dyadic, at_47 = midpoint_counts(2, 16), midpoint_counts(47, 47)
    assert dyadic['ordered_transverse'] * at_47['ordered_transverse'] == index
    fixed = [marked_nodes, 0, 0, 0]
    for dyadic_action, odd_action in [('fixed_by_F', 'fixed_by_F'), ('fixed_by_F_swap', 'fixed_by_F'),
                                      ('fixed_by_F', 'fixed_by_F_swap'), ('fixed_by_F_swap', 'fixed_by_F_swap')]:
        fixed.append(len(rational_nodes) * dyadic[dyadic_action] * at_47[odd_action])
    # The three bits represent W256, W2209, and Frobenius; g has sign - for each.
    numerator = sum((-1)**mask.bit_count() * count for mask, count in enumerate(fixed))
    assert numerator % 8 == 0
    dyadic_rank = dyadic_new_space()
    assert dyadic_rank == 48
    # The 47-type character vanishes at rational midpoints (regular split Frobenius).
    # At a nonrational midpoint the trace on its exchanged summand is also zero.
    per_type = len(roots) * dyadic_rank * (47-1) // 2
    return {
        'new_dyadic_dimension_with_negative_sign': dyadic_rank,
        'dimension_after_47_type_per_embedding': per_type,
        'dimension_after_both_47_types_over_Q': 2*per_type,
        'split_Cartan_midpoints': {'at_2': dyadic, 'at_47': at_47,
                                   'fixed_counts_bit_order_W256_W2209_F': fixed,
                                   'dimension_with_three_negative_signs': numerator // 8},
        'inputs_sha256': {'heegner_residue': residue_hash, 'heegner_chains': chain_hash},
        'quotient_tested': 'J0(349), by forgetting the entire tame cyclic subgroup',
        'quadratic_field_basis': '1,t with t^2=2 over F349; s is the lexicographically smaller branch',
        'rational_nodes': rational_nodes, 'quadratic_pairs': pairs,
        'nontrivial_pair_count': sum(pair['z_to_50'] != [1, 0] for pair in pairs),
        'trace_exponent_mod_7': m % 7,
        'normalization_genus': genus, 'full_level_marked_nodes': marked_nodes,
        'F349_gonality_lower_bound': (marked_nodes + Q**2) // (Q**2 + 1),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result = (json.dumps(compute(), indent=2, sort_keys=True) + '\n').encode()
    path = Path(__file__).with_suffix('.json')
    if args.check:
        if result != path.read_bytes():
            raise ValueError('Replay differs from the stored toric edge certificate')
        print('Toric edge certificate verified')
    else:
        path.write_bytes(result)


if __name__ == '__main__':
    main()
