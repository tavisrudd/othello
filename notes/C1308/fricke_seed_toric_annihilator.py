"""Recover the integral tame-level T3 annihilator by bounded CRT on modular symbols."""

import argparse
import hashlib
import json
from math import prod
from pathlib import Path

from sage.all import GF, PolynomialRing, ZZ, prime_range
from fricke_seed_toric_separator import Symbols

HERE = Path(__file__).resolve().parent


def characteristic(prime):
    t = int(GF(prime)(3).sqrt())
    parts = []
    for root in (t, prime-t):
        symbols = Symbols(prime, root)
        projection, pivots = symbols.quotient()
        T = symbols.hecke(3, projection, pivots)
        assert T.nrows() == 92
        parts.append(T.charpoly())
        symbols.operator.cache_clear()
    return [int(c) for c in (parts[0]*parts[1]).list()]


def compute():
    # Each eigenvalue of T3 has modulus at most four (cuspidal or Eisenstein).
    # The sum of the absolute values of the coefficients is at most 5^184.
    bound = 5**184
    modulus, residues, used = 1, [0]*185, []
    for sage_prime in prime_range(65003, 68000):
        p = int(sage_prime)
        if pow(3,(p-1)//2,p) != 1:
            continue
        coeffs = characteristic(p)
        inverse = pow(modulus,-1,p)
        residues = [r + modulus*((c-r)*inverse % p) for r,c in zip(residues,coeffs)]
        modulus *= p
        used.append(p)
        if modulus > 2*bound:
            break
    assert modulus > 2*bound
    coeffs = [r if 2*r < modulus else r-modulus for r in residues]
    assert sum(map(abs,coeffs)) <= bound and coeffs[-1] == 1
    ring = PolynomialRing(ZZ,'X')
    characteristic_poly = ring(coeffs)
    factors = list(characteristic_poly.factor())
    # The type at 47 is cuspidal and the good-prime operator is semisimple on compact homology.
    annihilator = prod(f for f,_ in factors)
    value = int(annihilator(-1))
    assert value % 7
    return {
        'coefficient_bound':str(bound), 'crt_modulus':str(modulus), 'crt_primes':used,
        'characteristic_factors':[{'ascending':list(map(int,f.list())), 'multiplicity':int(m)} for f,m in factors],
        'annihilator_ascending':list(map(int,annihilator.list())),
        'annihilator_at_minus_one': value, 'degree':int(annihilator.degree()),
        'tame_input_sha256':{name:hashlib.sha256((HERE/name).read_bytes()).hexdigest()
                             for name in ('fricke_seed_toric_type.json','fricke_seed_toric_dyadic.json')},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    raw=(json.dumps(compute(),indent=2,sort_keys=True)+'\n').encode()
    path=Path(__file__).with_suffix('.json')
    if args.check:
        if raw != path.read_bytes():
            raise ValueError('Exact normalization annihilator differs from replay')
        print('Exact normalization annihilator verified')
    else:
        path.write_bytes(raw)


if __name__=='__main__':
    main()
