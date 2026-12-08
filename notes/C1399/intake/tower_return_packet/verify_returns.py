#!/usr/bin/env python3
"""Independent finite-field, return, ramification and path-kernel checks."""
import json
from collections import Counter
from functools import lru_cache
from math import isqrt
from pathlib import Path
from fractions import Fraction

OUT = Path(__file__).resolve().parent / 'results'


def g(t,u):
    return u**3-(t**3+36*t*t+270*t)*u*u-(729*t*t+26244*t)*u-531441*t


def quartic(t,u,p):
    return (t*(u+27)*(u+243)**3-(t+27)*(t+3)**3*u**3)%p


def roots(t,p):
    return [u for u in range(p) if g(t,u)%p==0]


def roots_quartic(t,p):
    fricke=729*pow(t,-1,p)%p
    r=[u for u in range(p) if quartic(t,u,p)==0]
    assert fricke in r
    return [u for u in r if u!=fricke]


def curve_count(p,a2,a4,a6):
    sq=Counter(y*y%p for y in range(p))
    return 1+sum(sq[(x**3+a2*x*x+a4*x+a6)%p] for x in range(p))


def root_coeff(t):
    return -27*(t-5)**2*(t+3)*(t+27),54*(t-5)**3*(t+27)*(t*t+18*t-27)


def return_cycle(p,t):
    start=t; path=[]
    while True:
        assert t not in path
        path.append(t)
        r=roots(t,p)
        assert r==roots_quartic(t,p) and len(r)==1
        t=r[0]
        if t==start: return path


def start(p,side,exponent=1):
    q=p**exponent
    return (-729*pow(11,-1,q) if side=='plus' else -11)%q


def states(p,side,method,maxsteps=40000):
    q=p*p
    s=((start(p,side,2),1),); seen={}; seq=[]
    @lru_cache(None)
    def r(t): return roots(t,p) if method=='hensel' else roots_quartic(t,p)
    @lru_cache(None)
    def children(t):
        out=[]
        for u in r(t%p):
            assert u and g(t,u)%p==0
            d=(3*u*u-2*(t**3+36*t*t+270*t)*u-(729*t*t+26244*t))%p
            assert d
            if method=='hensel':
                v=(u-p*(g(t,u)//p)*pow(d,-1,p))%q
            else:
                v,=[u+k*p for k in range(p) if g(t,u+k*p)%q==0]
            assert g(t,v)%q==0
            out.append(v)
        return out
    for n in range(maxsteps):
        if s in seen: return {'preperiod':seen[s],'period':n-seen[s],'states':seq}
        seen[s]=n;seq.append(s);c=Counter()
        for t,k in s:
            for u in children(t):c[u]+=k
        s=tuple(sorted(c.items()))
    raise AssertionError('no state repeat')


def status(p,state):
    hits=[(t,m) for t,m in state if t%p==5]
    if not hits:return 'absent'
    if len(hits)==1 and hits[0][1]==1:return 'higher' if hits[0][0]==5 else 'one'
    return 'multiple'


def at(row,n):
    a,b=row['preperiod'],row['period']
    return row['states'][n if n<len(row['states']) else a+(n-a)%b]


def prime(p):
    assert p>11 and all(p%d for d in range(2,isqrt(p)+1))
    N=curve_count(p,-1,3,1); a=p+1-N; D=4*p-a*a
    assert D>0 and a and isqrt(D)**2!=D and (D%3 or isqrt(D//3)**2!=D//3)
    return {'p':p,'count':N,'trace':a,'D':D}


def common_action(n):
    N=3**n; inv={d:pow(d,-1,N) for d in range(N) if d%3}; plus=set();minus=set();pairs=set();both0=set()
    for b in range(N):
        for c in range(N):
            for d in inv:
                P=tuple((c+d*x)*pow(1+3*b*x,-1,N)%N for x in range(N))
                Q=tuple((b+x)*pow(d+3*c*x,-1,N)%N for x in range(N))
                plus.add(P);minus.add(Q);pairs.add((P,Q));both0.add((P[0],Q[0]))
    assert len(plus)==len(minus)==2*3**(3*n-2)
    assert len(pairs)==2*3**(3*n-1) and len(both0)==N*N
    return {'n':n,'individual':len(plus),'joint':len(pairs),'ordered_pair_orbit':len(both0)}


def norm_sibling(p,t,r):
    B=(r-t**3-36*t*t-270*t)%p;C=(B*r-729*t*t-26244*t)%p
    assert (r*C-531441*t)%p==0
    assert pow((B*B-4*C)%p,(p-1)//2,p)==p-1
    def add(a,b):return ((a[0]+b[0])%p,(a[1]+b[1])%p)
    def mul(a,b):return ((a[0]*b[0]-C*a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0]-B*a[1]*b[1])%p)
    u=(0,1)
    a,b=mul(mul(add(u,(-5,0)),add(u,(243,0))),add(add(mul(u,u),mul((-486,0),u)),(-19683,0)))
    norm=(a*a-B*a*b+C*b*b)%p
    assert norm
    return {'parent':t,'child':r,'quadratic':[1,B,C],'norm':norm,'square':pow(norm,(p-1)//2,p)==1}


def main():
    OUT.mkdir(exist_ok=True)
    returns=[]
    for p in (23,71,653):
        for side in ('plus','minus'):
            t=start(p,side); path=return_cycle(p,t); A,B=root_coeff(t)
            N=curve_count(p,0,A,B); markers=[s for s in range(p) if s*s%p==t]
            assert len(markers)==2 and all(s not in (0,1) for s in markers)
            assert (4*A**3+27*B**2)%p!=0
            assert len(path)==(20 if p==653 else 3)
            assert N==curve_count(p,-1,3,1)
            returns.append({'p':p,'side':side,'path':path,'period':len(path),'root_count':N,'markings':markers,
                            'return_sibling':norm_sibling(p,path[-1],path[0])})
            print('PASS return',p,side,path,'#R',N, 'markings',markers)
    for ell in (7,29):
        a=3+1-curve_count(3,-1,-77,289)
        assert a==-1 and pow((a*a-12)%ell,(ell-1)//2,ell)==ell-1
    print('PASS mod-7 and mod-29 Frobenius irreducibility at 3; multiplicative inertia at 11 is the other input')
    cyc={}
    for p in (17,43,107):
        prime(p)
        for side in ('plus','minus'):
            a=states(p,side,'hensel');b=states(p,side,'brute')
            assert a==b
            cyc[f'{p}:{side}']=a
            print('PASS independent lifted states',p,side,a['preperiod'],a['period'])
    # Complete periodic state comparison, not a numerical cutoff.
    assert (cyc['43:minus']['preperiod'],cyc['43:minus']['period'])==(1,14)
    assert (cyc['43:plus']['preperiod'],cyc['43:plus']['period'])==(1,14)
    for key in ('17:plus','17:minus','107:plus','107:minus'):
        assert cyc[key]['preperiod']==0
    from math import lcm
    T=lcm(*(v['period'] for v in cyc.values()))
    for n in range(1,T+1):
        assert status(43,at(cyc['43:minus'],n))==('higher' if n%14==8 else 'one')
        assert status(43,at(cyc['43:plus'],n))==('higher' if n%14==7 else 'one')
        assert status(17,at(cyc['17:minus'],n))=='absent'
        assert status(107,at(cyc['107:minus'],n))=='absent'
        if n%2:
            assert any(status(p,at(cyc[f'{p}:plus'],n))=='one' for p in (17,107))
    print('PASS every odd depth has a plus-only valuation witness and a reverse witness; full residue period',T)
    # Extra reverse certificates: independent root enumeration in two formulations;
    # Hensel lift vs direct lifting is replayed for p=43,17,107 above.
    for p in (911,1733):
        prime(p)
        a=states(p,'minus','hensel');cyc[f'{p}:minus']=a
        assert a['preperiod']==0
        for n in range(1,a['period']+1):
            expected=('one' if n%10==6 else 'absent') if p==911 else ('absent' if n%12!=6 else ('higher' if n%5196==4230 else 'one'))
            assert status(p,at(a,n))==expected
        # Recheck the roots of every reduced parent via quartic, independent of cubic.
        for t in {t%p for s in a['states'] for t,k in s}:
            assert roots(t,p)==roots_quartic(t,p)
        print('PASS extra reverse witness',p,a['period'])
    assert cyc['911:minus']['period']==130 and cyc['1733:minus']['period']==5196
    acts=[common_action(n) for n in (1,2,3)]
    print('PASS exact two-sided quotient and ordered-pair orbit enumeration',acts)
    # Period-one candidate and explicit local obstruction to coefficient 7.
    p,t=43,8;A,B=root_coeff(t);N=curve_count(p,0,A,B);a=p+1-N
    assert t in roots(t,p) and N==34 and pow(t,(p-1)//2,p)==p-1
    # det(1-F) on Sym^5(T_l)(-2), derived from reciprocal pairs of eigenvalues.
    s3=a**3-3*p*a;s5=a**5-5*p*a**3+5*p*p*a
    det=Fraction((p+1-a)*(p*(p+1)-s3)*(p*p*(p+1)-s5),p**3)
    assert det.numerator%7!=0 and det.numerator%17==0
    cand={'p':p,'t':t,'root_count':N,'trace':a,'forward_roots':roots(t,p),'marking_nonsplit':True,'determinant':str(det)}
    print('PASS period-one candidate; 7-adic local target zero; 17-adic detector not computed',cand)
    result={'returns':returns,'ramification_cycles':cyc,'group_checks':acts,'period_one_candidate':cand}
    (OUT/'certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    print('PASS all checks (Fano detector nonvanishing is an imported assumption)')

if __name__=='__main__':main()
