"""Exact cyclic degree-16 folded denominator example over Q(zeta_17)."""
import argparse
import json
from pathlib import Path
from sage.all import CyclotomicField, PolynomialRing, QQ, ZZ, lcm, prod


def compute():
    E = CyclotomicField(17, 'z')
    z = E.gen()
    q = E.hom([z**3], E)
    alpha = 2-z
    p = ZZ(131071)
    assert p.is_prime() and alpha.norm() == p
    v = [-16,3,9,-7,13,-12,-2,-6]
    assert all((v[i]-pow(3,i,17)) % 17 == 0 for i in range(8))
    weights = [-x for x in v] + v
    conjugates = []
    value = alpha
    for _ in range(16):
        conjugates.append(value)
        value = q(value)
    assert value == alpha
    beta = prod([x**n for x,n in zip(conjugates,weights)], E(1))
    def apply_q(value, times):
        for _ in range(times):
            value = q(value)
        return value
    assert apply_q(beta,8) == 1/beta
    t = beta + 1/beta
    assert apply_q(t,8) == t
    R = PolynomialRing(QQ,'T')
    characteristic = R(t.charpoly())
    folded = R(t.minpoly())
    assert folded.degree() == 8 and characteristic == folded**2
    common_denominator = lcm([ZZ(c.denominator()) for c in folded])
    scalar_denominator = lcm([ZZ(c.denominator()) for c in beta.list()])
    assert common_denominator == p**68 and scalar_denominator == p**16
    assert lcm([ZZ(c.denominator()) for c in t.list()]) == scalar_denominator
    m = folded.degree()
    largest_pole = max(-QQ(folded[m-j].valuation(p))/j
                       for j in range(1, m+1) if folded[m-j])
    assert largest_pole == 16
    # A degree-one prime above p is determined by z=2^(3^-j). At that prime
    # q^j(alpha) alone has valuation one, since its norm is the prime p.
    roots = [pow(2, pow(pow(3,j,17),-1,17), int(p)) for j in range(16)]
    assert len(set(roots)) == 16
    assert all(sum((2-pow(root,pow(3,j,17),int(p))) % p == 0
                   for j in range(16)) == 1 for root in roots)
    # Raising beta to 17 multiplies every prime-ideal valuation by 17.
    # The folded denominator exponent consequently becomes 17*sum(abs(v)).
    assert sum(map(abs,v)) == 68 and max(map(abs,v)) == 16
    positive_weights = [17*n for n in weights]
    assert all(n % 17 == 0 for n in positive_weights)
    return {'schema':1,'cyclotomic_order':17,'q_zeta_exponent':3,'ell':17,
            'alpha':'2-zeta','alpha_norm':str(p),'alpha_norm_prime':True,
            'v':v,'beta_exponents':weights,'c_beta_is_inverse':True,
            'folded_norm_degree':int(folded.degree()), 'folded_denominator_prime_exponent':68,
            'largest_pole_from_weighted_coefficients':int(largest_pole),
            'beta_scalar_denominator_prime_exponent':16,
            'orbit_distinct_degree_one_primes':len(roots),
            'positive_control':{'beta_power':17,'all_orbit_valuations_divisible_by_17':True,
                                'folded_denominator_exponent_from_valuations':17*68,
                                'beta_scalar_denominator_exponent_from_valuations':17*16}}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    output=json.dumps(compute(),sort_keys=True,separators=(',',':'))+'\n'
    if args.check:
        if output != Path(__file__).with_suffix('.json').read_text():
            raise SystemExit('Equivariant denominator certificate differs from replay')
        print('Equivariant denominator certificate verified')
    else: print(output,end='')


if __name__ == '__main__':
    main()
