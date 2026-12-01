"""Check the inverse-isogeny septic at the two marked mirror fibres."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from sage.all import GF, PolynomialRing, ZZ, pari
from fricke_seed_product_order import canonical_json

HERE = Path(__file__).resolve().parent
P = 349


def compute():
    field_bytes = (HERE/'fricke_seed_mirror_field.json').read_bytes()
    field = json.loads(field_bytes)['result']
    starter = field['crt_starter']
    assert starter['base_root'] == 75
    pari.allocatemem(100_000_000, 900_000_000, silent=True)
    quadratic = field['models']['quadratic']['absolute_polynomial_ascending']
    nf = pari.nfinit([pari.Polrev(quadratic, 'z'), [2, 7, 11, 47, 349]])
    place = nf.idealprimedec(P)[starter['selected_quadratic_prime_index_over_349']]
    mod = nf.nfmodprinit(place)
    terms = starter['quadratic_integer_basis_terms']
    assert terms == [[15, 1]]
    actual = 1 + nf.nfmodpr(nf.nf_get_zk()[15], mod)
    assert str(actual) == 'z + 1'
    assert str(actual**((P**2-1)//7)) == starter['nontrivial_seventh_residue_symbol']
    # The field certificate uses PARI's residue generator z with z²=-247
    # and the selected quadratic integral basis vector has residue z.
    prime = GF(P)
    pol = PolynomialRing(prime, 'Z')
    Z = pol.gen()
    residue = GF(P**2, 'z', modulus=Z**2+247)
    z = residue.gen()
    alpha = 1+z
    symbol = alpha**((P**2-1)//7)
    assert symbol == 325*z+338 and symbol != 1 and symbol**7 == 1

    # In the split cubic, choose the cyclic order corresponding to σ with
    # κ(σ)=3. σ³ is quadratic conjugation, which is 349-Frobenius.
    def sigma(v):
        return (v[2]**P, v[0]**P, v[1]**P)
    def power(v, n):
        return tuple(x**n for x in v)
    def mul(v, w):
        return tuple(x*y for x,y in zip(v,w))
    def apply(v, n):
        for _ in range(n % 6):
            v = sigma(v)
        return v
    def ratio(v, w):
        return mul(v, power(w,-1))
    def inverse_isogeny(v):
        return apply(ratio(ratio(v, apply(v,3)), ratio(apply(v,2), apply(v,5))),5)
    def projected(v):
        weights = (-1,2,3,1,-2,-3)
        out = (residue.one(),)*3
        for i,n in enumerate(weights):
            out = mul(out,power(apply(v,i),n))
        return out
    ring = PolynomialRing(ZZ, 's')
    s = ring.gen()
    modulus = s**6-1
    group_identity = ((s**5-3)*s**5*(1-s**2)*(1-s**3) -
                      (-1+2*s+3*s**2+s**3-2*s**4-3*s**5)) % modulus
    assert group_identity == 0

    def result(name, values, weighted):
        Q = inverse_isogeny(values)
        assert ratio(apply(Q,5),power(Q,3)) == projected(values)
        A = Q[0]
        B = apply(Q,1)[0]
        beta = (A**2*B)**(-1)
        assert A**P == A**(-1) and beta**P == beta**(-1)
        polY = PolynomialRing(residue, 'Y')
        Y = polY.gen()
        algebra = polY.quotient(Y**7-beta, 'y')
        y = algebra.gen()
        weight = z if weighted else residue.one()
        opposite = weight**P
        trace = (weight*y+opposite*y**(-1) + A*weight*y**3 +
                 A**(-1)*opposite*y**(-3) + A*weight*y**2 +
                 A**(-1)*opposite*y**(-2))
        characteristic = trace.charpoly('T')
        assert characteristic.degree() == 7
        assert all(c**P == c for c in characteristic)
        f = PolynomialRing(prime, 'T')([prime(c) for c in characteristic])
        factors = sorted([[int(g.degree()),int(e)] for g,e in f.factor()])
        return {'base_root':name, 'beta_seventh_power':bool(beta**((P**2-1)//7) == 1),
                'weighted_trace':weighted, 'polynomial_ascending':list(map(int,f.list())),
                'factor_degrees_multiplicities':factors,
                'separable':bool(f.gcd(f.derivative()).degree() == 0)}

    first = result(75,(alpha,residue.one(),residue.one()),False)
    second = result(278,(residue.one(),)*3,True)
    assert not first['beta_seventh_power'] and first['factor_degrees_multiplicities'] == [[7,1]]
    assert second['beta_seventh_power'] and second['factor_degrees_multiplicities'] == [[1,1]]*7
    return {'schema':1,'mirror_field_sha256':sha256(field_bytes).hexdigest(),
            'starter_quadratic_residue_minpoly_ascending':[247,0,1],
            'starter_quadratic_residue_alpha':[1,1],
            'group_ring_identity_checked':True,'marked_fibres':[first,second]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    output=canonical_json(compute())
    if args.check:
        if output != Path(__file__).with_suffix('.json').read_bytes():
            raise SystemExit('Torus septic certificate differs from replay')
        print('Torus septic certificate verified')
    else: print(output.decode(),end='')


if __name__=='__main__': main()
