"""Bound the degrees of the two functions that need marked-CM evaluations."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SHORT = HERE / 'fricke_seed_toric_miller_short_divisor.json'


def digest(array):
    return hashlib.sha256(array.tobytes(order='C')).hexdigest()


def carry_control():
    from sage.all import EllipticCurve, GF

    curve = EllipticCurve(GF(29), [1, 7])
    torsion = curve(0, 6)
    plus, minus = curve(1, 3), curve(1, 26)
    assert torsion.order() == 7

    def line_quotient(A, B, at):
        if A == -B:
            return at[0] - A[0]
        if A == B:
            slope = (3*A[0]**2 + curve.a4()) / (2*A[1])
        else:
            slope = (B[1] - A[1]) / (B[0] - A[0])
        return (at[1] - A[1] - slope*(at[0] - A[0])) / (at[0] - (A+B)[0])

    def miller(at):
        f3 = line_quotient(torsion, torsion, at) * line_quotient(2*torsion, torsion, at)
        return f3**2 * line_quotient(3*torsion, 3*torsion, at) * line_quotient(6*torsion, torsion, at)

    numerator, denominator = miller(plus), miller(minus)
    symbol = (numerator / denominator)**4
    assert symbol.multiplicative_order() == 7
    return {'field': 29, 'a4_a6': [1, 7], 'torsion': [0, 6],
            'plus': [1, 3], 'minus': [1, 26], 'low_digit_divisor_degree': 0,
            'function_values': [int(numerator), int(denominator)], 'residue': int(symbol)}


def compute(values):
    reference = json.loads(SHORT.read_bytes())
    assert values.dtype.str == '<i8' and list(values.shape) == reference['array_shape']
    assert digest(values) == reference['array_sha256']
    genus = reference['normalization_quotient_genus']
    rational, irrational = values[..., 0], values[..., 1]
    candidates = []
    for a in range(-3, 4):
        for b in range(-3, 4):
            if a < 0 or (a == 0 and b <= 0):
                continue
            # Negation gives the same degree. The opposite sheet has the opposite digit.
            combined = a*rational + b*irrational
            low = ((combined + 3) % 7 - 3).astype(np.int8)
            degree = int(np.abs(low).sum(dtype=np.int64))
            candidates.append((degree, a, b))
    candidates.sort()
    assert len(candidates) == 24
    first = candidates[0]
    second = next(row for row in candidates if (first[1]*row[2] - first[2]*row[1]) % 7)
    rows = []
    for degree, a, b in (first, second):
        combined = a*rational + b*irrational
        low = ((combined + 3) % 7 - 3).astype(np.int8)
        carry = (combined - low) // 7
        assert np.array_equal(low + 7*carry, combined)
        rows.append({
            'basis_row': [a, b], 'low_digit_positive_degree': degree,
            'low_digit_signed_sheet_sha256_int8': digest(low),
            'carry_signed_sheet_sha256_int64': digest(np.asarray(carry, dtype='<i8')),
            'carry_positive_degree_before_picard_reduction': int(np.abs(carry).sum(dtype=np.int64)),
            'final_function_positive_degree_bound': degree + 7*2*genus,
        })
    return {
        'genus': genus, 'carry_representative_degree_bound': 2*genus,
        'basis_determinant_mod_7': (first[1]*second[2] - first[2]*second[1]) % 7,
        'distinct_signed_rows_up_to_negation': len(candidates),
        'elliptic_carry_control': carry_control(),
        'basis': rows, 'source_array_sha256': reference['array_sha256'],
        'input_sha256': {SHORT.name: hashlib.sha256(SHORT.read_bytes()).hexdigest()},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--array', type=Path, help='Previously dumped certified short divisor array')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if args.array:
        values = np.load(args.array, allow_pickle=False)
    else:
        from fricke_seed_toric_miller_short_divisor import compute as short_divisors
        _, values = short_divisors()
    raw = (json.dumps(compute(values), indent=2, sort_keys=True) + '\n').encode()
    path = Path(__file__).with_suffix('.json')
    if args.check:
        if raw != path.read_bytes():
            raise ValueError('Balanced carry certificate differs from replay')
        print('Balanced carries, independent symbols and degree bounds verified')
    else:
        path.write_bytes(raw)


if __name__ == '__main__':
    main()
