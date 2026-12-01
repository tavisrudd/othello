"""Count a two-sided bounded-degree Jacobian and Miller schedule.

The input is the exact NPY array emitted by fricke_seed_toric_miller_short_divisor.py.
Only Python's standard library is needed; no point arithmetic is performed.
"""
import argparse
import ast
import hashlib
import json
from math import prod
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHORT = HERE / 'fricke_seed_toric_miller_short_divisor.json'
ROWS = ((1, -2), (3, 2))
GENUS = 2209
D = 2 * GENUS + 1


def read_array(path, reference):
    with path.open('rb') as stream:
        if stream.read(6) != b'\x93NUMPY':
            raise ValueError('Expected an NPY file')
        version = tuple(stream.read(2))
        if version == (1, 0):
            header_size = struct.unpack('<H', stream.read(2))[0]
        elif version in ((2, 0), (3, 0)):
            header_size = struct.unpack('<I', stream.read(4))[0]
        else:
            raise ValueError(f'Unsupported NPY version: {version}')
        header = ast.literal_eval(stream.read(header_size).decode('latin1'))
        data = stream.read()
    if header['descr'] != '<i8' or header['fortran_order'] or list(header['shape']) != reference['array_shape']:
        raise ValueError('Unexpected array format')
    if hashlib.sha256(data).hexdigest() != reference['array_sha256']:
        raise ValueError('Array digest mismatch')
    if len(data) != 8 * prod(header['shape']):
        raise ValueError('Array byte count mismatch')
    return data


def ceildiv(n, d):
    return (n + d - 1) // d


def cusp_witness():
    # Tate basis: first vector is multiplicative and the second a q-root.
    from fricke_seed_toric_dyadic import checkerboard_pairs, marked_type_action

    block_data = (HERE / 'fricke_seed_toric_dyadic.json').read_bytes()
    blocks = json.loads(block_data)['projector_signed_blocks']
    pairs = checkerboard_pairs()
    translation = (1, 1, 0, 1)
    frobenius = (349, 0, 0, 1)
    movements = {g: marked_type_action(g, pairs, blocks) for g in (translation, frobenius)}

    def line(g, x):
        a, b, c, d = g
        u, v = (a, c) if x == 47 else (a*x+b, c*x+d)
        return u * pow(v, -1, 47) % 47 if v % 47 else 47

    def move(g, mark):
        block, pair, sign = mark
        new_block, block_sign = movements[g][block]
        x, y = (line(g, z) for z in pair)
        return new_block, tuple(sorted((x, y))), sign*block_sign*(1 if x < y else -1)

    start = (0, (0, 47), 1)
    orbit = [start]
    for _ in range(752):
        orbit.append(move(translation, orbit[-1]))
    assert len(set(orbit[:-1])) == 752 and orbit[-1] == start
    unsigned_orbit = {mark[0] for mark in orbit[:-1]}
    unsigned = []
    block = start[0]
    while block not in unsigned:
        unsigned.append(block)
        block = movements[translation][block][0]
    assert len(unsigned) == 8 and block == start[0]
    assert len(unsigned_orbit) == 8
    assert orbit[376] == (0, (0, 47), -1)
    assert move(frobenius, start) == orbit[188]
    return {
        'dyadic_certificate_sha256': hashlib.sha256(block_data).hexdigest(),
        'field_order': 349,
        'tate_basis': ['multiplicative line', 'q-root line'],
        'mark': [0, [0, 47], 1],
        'translation_orbit_length': 752,
        'unsigned_dyadic_block_orbit_length': len(unsigned),
        'ramification_index_over_unsigned_cusp': 752 // len(unsigned),
        'deck_image_translation_exponent': 376,
        'frobenius_matrix': [349, 0, 0, 1],
        'frobenius_image_translation_exponent': 188,
        'conclusion': 'The corresponding smooth cusp is fixed by deck and Frobenius, so it is F349-rational.',
    }


def compute(path):
    reference = json.loads(SHORT.read_text())
    assert reference['normalization_quotient_genus'] == GENUS
    data = read_array(path, reference)
    rows = []
    for a, b in ROWS:
        layers = [0] * 64
        low_degree = 0
        max_carry = 0
        for x, y in struct.iter_unpack('<qq', data):
            value = a*x + b*y
            low = (value + 3) % 7 - 3
            carry = (value - low) // 7
            assert low + 7*carry == value
            low_degree += abs(low)
            z = abs(carry)
            max_carry = max(max_carry, z)
            for bit in range(z.bit_length()):
                layers[bit] += (z >> bit) & 1
        layers = layers[:max_carry.bit_length()]
        packs = [ceildiv(size, D) for size in layers]
        assert all(packs)
        bits = len(packs)
        # Each deck pair has opposite coefficients; positive and negative
        # sides therefore have the same number of points in every layer.
        side_pack_additions = sum(p - 1 for p in packs)
        side_horner_doublings = bits - 1
        side_horner_additions = bits - 1
        digit_packs = ceildiv(low_degree, D)
        rational_packs = [ceildiv(size, D-1) for size in layers]
        rational_digit_packs = ceildiv(low_degree, D-1)
        rational_ordinary = sum(p-1 for p in rational_packs) + 2*(bits-1) + 2
        rows.append({
            'basis_row': [a, b],
            'low_digit_positive_degree': low_degree,
            'carry_max_absolute_coefficient': max_carry,
            'carry_layer_points_per_side_lsb_first': layers,
            'carry_layer_packs_per_side_lsb_first': packs,
            'ordinary': {
                'pack_additions_both_sides': 2*side_pack_additions,
                'horner_doublings_both_sides': 2*side_horner_doublings,
                'horner_additions_both_sides': 2*side_horner_additions,
                'final_negative_side_inverse': 1,
                'final_difference_addition': 1,
                'total_including_inverse': 2*(side_pack_additions + side_horner_doublings + side_horner_additions) + 2,
            },
            'rational_place_deck_reuse': {
                'capacity': D-1,
                'carry_layer_packs_per_side_lsb_first': rational_packs,
                'ordinary_total_including_inverse': rational_ordinary,
                'digit_packs_per_side': rational_digit_packs,
                'evaluated_total_including_bridge': rational_digit_packs + 5,
            },
            'deck_reuse': {
                'ordinary_additions_and_doublings': side_pack_additions + side_horner_doublings + side_horner_additions,
                'ordinary_inverse_and_final_addition': 2,
                'ordinary_total_including_inverse': side_pack_additions + side_horner_doublings + side_horner_additions + 2,
                'evaluated_total_including_bridge': digit_packs + 5,
            },
            'evaluated': {
                'digit_packs_per_side': digit_packs,
                'digit_pack_additions_both_sides': 2*(digit_packs - 1),
                'seven_R_additions_chain_1_2_3_6_7': 4,
                'add_seven_R_to_positive_side': 1,
                'final_equal_class_bridge': 1,
                'total_including_bridge': 2*digit_packs + 4,
            },
        })
    return {
        'schema': 1,
        'array_sha256': reference['array_sha256'],
        'fixed_anchor_cusp': cusp_witness(),
        'rational_batching_convention': 'For Frobenius orbits of degree one or two, put quadratic places first and then rational points, with capacity d-1; padding is rational and no orbit is split. For a deck-invariant divisor H, use a fixed invariant correction dO-H in every seed; it cancels in the difference of the positive chain and its deck transform.',
        'deck_reuse_convention': 'Take P0 to be the fixed cusp. Apply deck to the positive chain to obtain the negative chain. Track values at both CM points and their deck images. The independently selected R need not be deck-anti-invariant.',
        'genus': GENUS,
        'anchor_divisor_degree': D,
        'seed': 'An effective multiset of at most d points, padded with P0, represents E-dP0.',
        'carry': 'For each binary layer, build positive and negative sides separately, then combine layers by high-to-low binary Horner. Invert the negative result and add.',
        'representative_selection': 'Select a CM-disjoint representative R=E-H of the actual carry class by Riemann-Roch. This selection is excluded from the operation counts.',
        'evaluation': 'Build the two low-digit sides, form 7R by the listed chain, add it to the positive side, and evaluate an explicit bridge function between the equal final classes.',
        'counting_convention': 'One abstract Jacobian addition or doubling is one operation. The ordinary inverse is counted separately as one operation. The bridge is one evaluated operation. Seed construction, representative selection, and conversion to specific Khuri-Makdisi primitives are not included.',
        'rows': rows,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--array', required=True, type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    raw = json.dumps(compute(args.array), indent=2, sort_keys=True) + '\n'
    output = Path(__file__).with_suffix('.json')
    if args.check:
        if output.read_text() != raw:
            raise ValueError('Schedule certificate differs from replay')
        print('Two-sided Miller schedule verified')
    else:
        output.write_text(raw)


if __name__ == '__main__':
    main()
