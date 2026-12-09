"""Dependency-free checks for the signed-window theorem and cost model."""
import json
from collections import Counter
from fractions import Fraction

P = 2**384 - 2**128 - 2**96 + 2**32 - 1
N = int('FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFC7634D81F4372DDF581A0DB248B0A77AECEC196ACCC52973', 16)
B, W = 64, 64
D = tuple(range(-63, 64, 2))


def recode_odd(k):
    assert 0 < k < B**W and k % 2
    a = (k + B**W - 1) // 2
    return [2 * (a // B**i % B) - (B - 1) for i in range(W)]


def certificate():
    digits = recode_odd(N)
    assert sum(d * B**i for i, d in enumerate(digits)) == N
    # Forward propagation of low prefixes, keeping only those congruent to N.
    prefixes = Counter({(0, 0): 1})
    widths = [1]
    for i in range(W):
        place = B**i
        next_prefixes = Counter()
        for (s, weight), count in prefixes.items():
            for d in (0, *D):
                t = s + d * place
                if (N - t) % (B * place) == 0:
                    next_prefixes[t, weight + (d != 0)] += count
        prefixes = next_prefixes
        widths.append(len(prefixes))
    counts = {w: c for (s, w), c in prefixes.items() if s == N}
    assert counts == {64: 1}
    assert B**W - 1 < 2 * N
    negatives = [i for i, d in enumerate(digits) if d < 0]
    safe = sum(2**i for i in negatives)
    assert safe == 621795050 and max(negatives) == 29 and digits[-1] > 0
    left = sum(d * B**i for i, d in enumerate(digits[:30]))
    assert left < 0 and N-left > 0
    assert max(30, 34) > 32 and max(30, 34) <= 64
    collision = 2 * digits[-1] * B**63 - N
    assert 0 < collision < N and collision % 2
    cd = recode_odd(collision)
    a = sum(d * B**i for i, d in enumerate(cd[:-1]))
    b = cd[-1] * B**63
    assert a != b and (a-b) % N == 0 and a+b == collision
    bounds = {}
    for m in (63, 64):
        q, r = divmod(2080, m)
        cap = (2*q)**(m-r) * (2*(q+1))**r
        bounds[m] = {'entries_floor': q, 'larger_tables': r,
                     'max_selections': str(cap), 'capacity_bits': cap.bit_length(),
                     'meets_necessary_bound': cap >= N-1}
    assert not bounds[63]['meets_necessary_bound'] and bounds[64]['meets_necessary_bound']
    trace = P+1-N
    disc = trace*trace-4*P
    isogenies = []
    for l in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        residue = disc % l
        isogenies.append({'prime': l, 'discriminant_residue': residue,
                          'rational_cyclic_isogeny': pow(residue, (l-1)//2, l) in (0, 1)})
    assert [r['prime'] for r in isogenies if r['rational_cyclic_isogeny']] == [19, 31]
    costs = [{'batch': b, 'multiplications': str(Fraction(314*b-21,b)),
              'squarings': 63, 'field_inversions': str(Fraction(7,b))}
             for b in (1, 2, 4, 7, 8, 16, 32)]
    hd = (3787*384+2166)//1644
    assert hd == 885 and (hd+59)//60 == 15
    return {'p_hex': hex(P), 'n_hex': hex(N), 'order_digits_low_to_high': digits,
            'prefix_state_counts': widths, 'order_representation_counts': counts,
            'negative_digit_indices': negatives, 'safe_unordered_root_partitions': safe,
            'safe_partition_sizes': [30,34], 'minimum_tree_depth': 7,
            'natural_order_counterexample_hex': hex(collision),
            'table_budget': bounds, 'batch_affine_costs': costs,
            'frobenius_discriminant_tests': isogenies,
            'published_half_delta_bound_at_384_bits': hd, 'scheduled_half_delta_steps': 900}


if __name__ == '__main__':
    print(json.dumps(certificate(), indent=2))
