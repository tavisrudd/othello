#!/usr/bin/env python3
"""Replay only the certified sieve primes, using direct point counts and direct h enumeration."""
from math import gcd,lcm,isqrt
from pathlib import Path
import json

# Fixed prime sequences from discovery. No dependency on discovery output.
PRIMES={31:[7,47,89,677,4049,29,701,839,2039,311,173,977,1877,659,821,1277,9677],
        1:[7,47,89,677,4049,839,311,2039,593,139,701,977,37,13,17,9677,12239,16937,51803,128939,404483,461891,1414381]}
Q=(25,4320,670761,6018624,18110547,3149280,492075)

def hom(cs,a,b):
    v=cs[0];bp=1
    for c in cs[1:]:
        bp*=b;v=v*a+c*bp
    return v

def isprime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def add(P,R,p):
    if P is None:return R
    if R is None:return P
    x,y=P;t,u=R
    if x==t and (y+u+1)%p==0:return None
    if x==t:k=(3*x*x+258*x+930)*pow((2*y+1)%p,-1,p)%p
    else:k=(u-y)*pow((t-x)%p,-1,p)%p
    z=(k*k-129-x-t)%p
    return z,(k*(x-z)-y-1)%p

def mult(n,P,p):
    R=None
    while n:
        if n%2:R=add(R,P,p)
        P=add(P,P,p);n//=2
    return R

def merge(R,M,S,N):
    L=lcm(M,N);g=gcd(M,N)
    bins={}
    for x in S:bins.setdefault(x%g,[]).append(x)
    inv=pow(M//g,-1,N//g) if N//g>1 else 0
    return sorted((a+M*((b-a)//g*inv%(N//g)))%L for a in R for b in bins.get(a%g,[])),L

def square(x,p):
    return x%p==0 or pow(x%p,(p-1)//2,p)==1

def residue_x(d,p):
    # Direct h scan, independent of the quadratic reconstruction in refine.py.
    result=set()
    for a,b in [(1,0)]+[(a,1) for a in range(p)]:
        av=(a*a+27*b*b)%p
        if not square(d*av,p):continue
        if not square(d*hom(Q,a,b),p):continue
        result.add(1116*a*b*pow(av,-1,p)%p if av else None)
    return result

def count(p):
    return p+1+sum((0 if (r:=(4*(x**3+129*x*x+930*x+6006)+1)%p)==0 else (1 if square(r,p) else -1)) for x in range(p))

def main():
    rows={}
    for d,primes in PRIMES.items():
        R=[0];M=1;steps=[]
        for p in primes:
            assert isprime(p) and p not in [2,3,5,11,31,251]
            m=count(p);P=(0,77%p)
            # Order equality via all prime factors of m, independent of path enumeration.
            factors=[];t=m;q=2
            while q*q<=t:
                if t%q==0:
                    factors.append(q)
                    while t%q==0:t//=q
                q+=1
            if t>1:factors.append(t)
            assert mult(m,P,p) is None and all(mult(m//q,P,p) is not None for q in factors)
            X=residue_x(d,p);g=gcd(M,m)
            # For the final large primes m divides M: only test surviving multipliers.
            if M%m==0:
                R=[r for r in R if point_x(mult(r%m,P,p)) in X]
            else:
                S=[];T=None
                for i in range(m):
                    if point_x(T) in X:S.append(i)
                    T=add(T,P,p)
                assert T is None
                R,M=merge(R,M,S,m)
            steps.append({'p':p,'order':m,'modulus':M,'remaining':len(R)})
            print(d,p,m,M,len(R),flush=True)
        rows[d]={'modulus':M,'residues':R,'steps':steps}
    assert rows[31]['residues']==[]
    assert rows[1]['modulus']==90552000 and rows[1]['residues']==[1,2,45275999,45276001,90551998,90551999]
    Path(__file__).with_name('results').joinpath('mw_certificate.json').write_text(json.dumps(rows,indent=2)+'\n')

def point_x(P):return None if P is None else P[0]
if __name__=='__main__':main()
