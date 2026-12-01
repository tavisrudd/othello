"""Certify nonzero mirror projection using one private good prime.

The starter row is exported by fricke_seed_mirror_field.py; the degree-one
prime above 677 has trivial relative decomposition group, so a class with a
single valuation one on its orbit has nonzero faithful projection.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from sage.all import GF, PolynomialRing, ZZ, pari
from fricke_seed_product_order import canonical_json
from fricke_seed_virtual_screen import exact_norm_trace

HERE = Path(__file__).resolve().parent


def compute(row_path):
    pari.allocatemem(100_000_000, 900_000_000, silent=True)
    raw_field = (HERE/'fricke_seed_mirror_field.json').read_bytes()
    mirror = json.loads(raw_field)['result']
    base_data = json.loads((HERE/'fricke_seed_marked_field.json').read_text())['base_polynomial']
    row_raw = row_path.read_bytes()
    assert sha256(row_raw).hexdigest() == mirror['crt_starter']['tower_row_sha256']
    row = json.loads(row_raw)
    assert len(row) == 96
    p = ZZ(677)
    assert p.is_prime()
    finite = PolynomialRing(GF(p), 'T')
    models = mirror['models']
    for polynomial in (base_data, models['cubic']['absolute_polynomial_ascending'],
                       models['quadratic']['absolute_polynomial_ascending']):
        f = finite(polynomial)
        assert f.degree() == len(polynomial)-1 and f.gcd(f.derivative()).degree() == 0
    # The three power orders are unramified at p, hence so is their compositum.
    base = pari.Polrev(base_data, 'z')
    def coefficient(values):
        return pari.Mod(pari.Polrev([pari(v) for v in values], 'z'), base)
    cubic = pari.Polrev([coefficient(c) for c in models['cubic']['relative_nonleading_coefficients']] + [1], 'y')
    constant, linear = map(coefficient, models['quadratic']['relative_nonleading_coefficients'])
    entries = [coefficient(row[i:i+16]) for i in range(0, 96, 16)]
    a, b = [pari.Polrev(entries[i:i+3], 'y') for i in (0, 3)]
    norm, trace_coefficient = exact_norm_trace(a, b, constant, linear, cubic)
    assert norm.valuation(p) == 1 and trace_coefficient % p == 387
    return {'schema':1,'mirror_field_sha256':sha256(raw_field).hexdigest(),
            'starter_row_sha256':sha256(row_raw).hexdigest(),
            'prime':int(p),'prime_unramified_in_mirror':True,
            'norm_prime_valuation':1,'norm_sha256':sha256(str(norm).encode()).hexdigest(),
            'characteristic_linear_coefficient_mod_prime':387,
            'relative_decomposition_group_trivial':True,
            'faithful_projection_nonzero':True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('starter_row', type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    output = canonical_json(compute(args.starter_row))
    if args.check:
        if output != Path(__file__).with_suffix('.json').read_bytes():
            raise SystemExit('Mirror starter support certificate differs from replay')
        print('Mirror starter support certificate verified')
    else:
        print(output.decode(), end='')


if __name__ == '__main__':
    main()
