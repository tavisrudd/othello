"""Test the frozen bounded list; an optional PARI receipt is checked separately."""
import argparse
from decimal import Decimal
from fractions import Fraction as F
from pathlib import Path
import json
import re
import runpy
import sys
from math import isqrt

sys.dont_write_bytecode = True
common = runpy.run_path(str(Path(__file__).with_name('test.py')))
arb = common['arb']
rational = common['rational']
interval = common['interval']
enclosed = common['enclosed']
from_rational = common['from_rational']
simplest = common['simplest']
cap = 10**8


def farey_neighbor(q, sign, bound):
    a, b = q.numerator, q.denominator
    residue = (-sign * pow(a, -1, b)) % b if b > 1 else 0
    d = bound - (bound - residue) % b
    assert d > 0 and (a*d+sign) % b == 0
    return F((a*d+sign)//b, d)


def candidates(lo, hi, bound):
    first = simplest(lo,hi)
    if first.denominator > bound:
        return first,[]
    fractions = [first]
    for sign in (-1,1):
        q = farey_neighbor(first,sign,bound)
        while lo <= q <= hi:
            fractions.append(q)
            q = farey_neighbor(q,sign,bound)
    return first,sorted(q for q in fractions if q.numerator <= bound)


def remove_primes(n, primes):
    for p in primes:
        while n%p == 0:
            n//=p
    return n


def parity(q, p):
    k = 0
    for n in (q.numerator, q.denominator):
        while n%p == 0:
            k+=1
            n//=p
    return k%2


def test(base, pari):
    load = lambda name: json.loads((base/name).read_text())
    green, period, frames = load('green.json'), load('period.json'), load('frames.json')
    assert F(green['t']) == F(frames['t'])
    certline = next(x for x in (base/'value.out').read_text().splitlines() if x.startswith('derivative order=2 '))
    l,h = map(F,re.search(r'L=\[([^,]+),([^\]]+)\]',certline).groups())
    assert 0<l<=h
    A = enclosed(green['diagonal']['AA'][0]['potential_Xi'])
    B = enclosed(green['diagonal']['BprimeBprime'][0]['potential_Xi'])
    C = enclosed(green['mixed'][0]['potential_Xi'])
    adjustments = [sum((arb(int(p)).log()*v for p,v in row.items()),arb(0))
                   for row in frames['signed_target_log_corrections']]
    aa=(-A+adjustments[0])/4
    bb=16*(-B+adjustments[1])
    ab=(-C+adjustments[2])/4
    R=aa*bb-ab**2
    omega=enclosed(period['Omega_DW_n3'],'lo','hi')
    assert omega>0
    out=dict(t=green['t'], cap=cap,H_C=dict(AA=interval(aa),BB=interval(bb),AB=interval(ab)),
             R=interval(R),Omega=interval(omega))
    if not (aa>0 and R>0):
        return dict(out,status='positive definite matrix not certified')
    denom=2*omega*R
    q=from_rational(l).union(from_rational(h))/denom
    first,matches=candidates(rational(q.lower()),rational(q.upper()),cap)
    excluded=frames['excluded_primes']
    diagnostics=[p for p in excluded if p not in (2,3)]
    m=frames['square_class_multiplier']
    checks=[]
    for match in matches:
        scaled=m*match
        away=remove_primes(scaled.numerator*scaled.denominator,excluded)
        checks.append(dict(candidate=str(match),scaled=str(scaled),passes=isqrt(away)**2==away,
                           diagnostic_parity={p:parity(scaled,p) for p in diagnostics}))
    out.update(status='certified bounded test',q=interval(q),matches=list(map(str,matches)),
               minimum_denominator=first.denominator,least_denominator_fraction=str(first),
               secondary_multiplier=m,unrestricted_primes=excluded,secondary_tests=checks)
    if pari is not None:
        match=re.search(r'^Lsecond_at_2 = (.+)$',pari.read_text(),re.M)
        assert match and 'ERROR' not in pari.read_text()
        decimal=Decimal(match.group(1).replace(' ',''))
        assert len(decimal.as_tuple().digits)>=100, 'PARI receipt has fewer than 100 significant digits'
        num=F(decimal)
        assert l<=num<=h
        out['pari_100_digit_crosscheck']=dict(within_derivative=True,q=interval(from_rational(num)/denom))
    return out


def control():
    for n in (1,2,7,12):
        for l,h in [(F(1,14),F(1,6)),(F(1),F(9,4)),(F(1,4),F(3,4)),(F(3,2),F(3,2)),(F(61,70),F(89,70))]:
            brute=sorted({F(a,b) for a in range(1,n+1) for b in range(1,n+1) if l<=F(a,b)<=h})
            assert candidates(l,h,n)[1]==brute
    print('Exact Farey enumeration matches all 20 bounded brute-force controls.')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('case',nargs='?',type=Path)
    p.add_argument('--pari',type=Path)
    p.add_argument('--control',action='store_true')
    a=p.parse_args()
    if a.control:
        control()
    else:
        print(json.dumps(test(a.case,a.pari),indent=2,sort_keys=True))
