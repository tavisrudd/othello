#!/usr/bin/env python3
import csv
import json
import sys
from fractions import Fraction
from math import comb, gcd, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'original'))
from verify import a_poly, b_poly, cubic, det, det_factors, legendre, local, trace, valuation


def val(x, ell):
    x = Fraction(x)
    return valuation(x.numerator, ell) - valuation(x.denominator, ell)


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**0.5)+1))


def local_weights(p, ell, weights):
    a = trace(p)
    assert a % ell == (p+1) % ell and p % ell != 1
    rows = []
    for m in weights:
        r = (m-1)//2
        ev = [pow(p, i-r, ell) for i in range(m+1)]
        plus = [i for i, x in enumerate(ev) if x == 1]
        minus = [i for i, x in enumerate(ev) if x == ell-1]
        vplus = [valuation(f, ell) for f in det_factors(p,a,-1,r)]
        vminus = [valuation(f, ell) for f in det_factors(p,a,1,r)]
        assert sum(vplus) == val(det(p,a,-1,r),ell)
        assert len(plus) == len([v for v in vplus if v])
        assert len(minus) == len([v for v in vminus if v])
        rows.append(dict(m=m, plus_indices=plus, minus_indices=minus,
                         base_elementary_exponents=[v for v in vplus if v],
                         quadratic_elementary_exponents=sorted(v for v in vplus+vminus if v),
                         graph_scalar=pow(p-1,r,ell)*pow(comb(m,r),-1,ell)%ell,
                         calibration_scalar=pow(p-1,2*r,ell)*pow(comb(m,r),-1,ell)%ell))
    return rows


def check_path(p, ell, path):
    assert is_prime(p) and is_prime(ell) and ell>7 and p not in (2,3,5,11,ell)
    w=-729*pow(11,-1,p)%p
    assert path[0]==path[-1]==w and len(set(path[:-1]))==len(path)-1
    derivatives=[]; ds=[]
    for t,u in zip(path,path[1:]):
        assert cubic(t,u)%p==0
        derivatives.append((3*u*u-2*(t**3+36*t*t+270*t)*u-(729*t*t+26244*t))%p)
        ds.append(a_poly(t)*b_poly(u)%p)
    assert all(derivatives) and all(ds)
    delta=prod(ds)%p
    assert legendre(delta,p)==1 and legendre(w,p)==1
    a=trace(p); assert (p+1-a)%ell==0
    l=local(p,ell)
    assert l['plus_indices']==[3] and l['minus_indices']==[]
    assert l['det_1_minus_F']['valuation']==l['quadratic']['valuation']==1
    witness=next((q,trace(q)) for q in range(3,100) if is_prime(q) and q not in (11,ell) and legendre(trace(q)**2-4*q,ell)==-1)
    return dict(p=p,ell=ell,path=path,depth=len(ds),derivatives=derivatives,edge_squareclasses=ds,delta=delta,marking_character=legendre(w,p),trace=a,order=p+1-a,base_valuation=1,quadratic_valuation=1,residual_irreducible_frobenius=witness)


def poly_eval(cs,x):
    v=0
    for c in cs: v=v*x+c
    return v


def divide_linear(cs,x):
    out=[cs[0]]
    for c in cs[1:-1]:out.append(c+x*out[-1])
    assert cs[-1]+x*out[-1]==0
    return out


def parabolic():
    rows=[[int(x) for x in row] for row in csv.reader((HERE/'parabolic_traces.csv').open())]
    assert [row[0] for row in rows]==list(range(1,8))
    T=[row[-1] for row in rows]
    assert all(row[1]==7**row[0] and row[2]==row[1]-3 for row in rows)
    c=[1]
    for k in range(1,8):
        n=-sum(c[k-i]*T[i-1] for i in range(1,k+1))
        assert n%k==0;c.append(n//k)
    assert c[7]==0
    # Tr(F^8) mod 3: q=7^8, rational 3-isogeny character chi((t-5)(t+27)).
    # Sum over all t=-1; t=0 contributes +1, the additive t's zero.
    # Good sum -2; trace Sym^7 mod3=2*chi, both cusps contribute +1.
    t8mod3=-(2*(-2)+2)%3
    signs=[]
    for e in [1,-1]:
        C=c+[e*7**(4*(14-2*i))*c[i] for i in range(6,-1,-1)]
        t8=-8*C[8]-sum(c[8-i]*T[i-1] for i in range(1,8))
        signs.append(dict(normalized_det=e,trace8=t8,trace8_mod3=t8%3))
        if t8%3==t8mod3: chosen=C;chosen_sign=e
    assert chosen_sign==-1
    assert len([s for s in signs if s['trace8_mod3']==t8mod3])==1
    D=divide_linear(divide_linear(chosen,7**4),-7**4)
    assert poly_eval(D,7**4) and poly_eval(D,-7**4)
    return dict(rows=rows, traces=T, trace8_mod3=t8mod3, determinant_candidates=signs, normalized_det=chosen_sign, characteristic_polynomial_descending=chosen, degree12_factor_descending=D, plus_tate_multiplicity=1, minus_tate_multiplicity=1)


def main():
    paths=[(71,29,[37,40,48,37]),(2039,167,[1602,1730,1602]),(683,61,[120,67,559,120]),(4423,911,[1140,1628,2327,1140]),(8317,227,[2202,3335,1964,2202]),(11069,181,[940,7624,5157,940]),(105649,89,[47956,80703,47956]),(598427,1217,[271946,404683,429225,271946])]
    out=dict(detectors=[check_path(*args) for args in paths], higher_weights_43=local_weights(43,17,range(1,16,2)), parabolic=parabolic(), sym7_conductor=2**16*11**7, smallest_residual_orbits={str(l):l*l-1 for l in (17,29,31,61,167)})
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
