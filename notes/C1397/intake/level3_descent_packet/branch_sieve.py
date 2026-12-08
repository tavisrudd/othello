#!/usr/bin/env python3
from itertools import product
from math import gcd,isqrt,prod
from pathlib import Path
import json
import sympy as s
from sieve import hom
h,j=s.symbols('h j');w=h**3+9*h*h+27*h
A=h*h+27;Q=25*h**6+4320*h**5+670761*h**4+6018624*h**3+18110547*h*h+3149280*h+492075;P=A*Q
Jnum=(w+27)*(w+3)**3;Jden=w;D=s.fraction(s.cancel(s.diff(Jnum/Jden,h)))[0]
B=48828125*j**3-2905405697713962414326169600*j**2-1103478004447658994263213998080*j-247046233292997838215327351046144
Bcoeff=list(map(int,s.Poly(B,j).all_coeffs()));c=12288000
OUT=Path(__file__).with_name('results')

def support(vals):return sorted(set().union(*(set(s.factorint(abs(int(x)))) for x in vals)))
def v3(x):
    n=0
    while x%3==0:x//=3;n+=1
    return n

def verify():
    assert s.Poly(B,j).is_irreducible
    S1=support([2,3,5,s.discriminant(A,h),s.resultant(A,Q,h),s.resultant(A,w,h),s.resultant(A,D,h)])
    S2=support([2,3,5,s.discriminant(Q,h),s.resultant(A,Q,h),s.resultant(Q,w,h),s.resultant(Q,D,h)])
    assert S1==[2,3,5,11,23,31]
    assert S2==[2,3,5,11,31,131,251,1021,81359,1733651]
    assert s.factor(s.resultant(A,Jnum-j*Jden,h))==59049*(j+c)**2
    assert s.expand(s.resultant(Q,Jnum-j*Jden,h)-3**36*B**2)==0
    G=h*h+9*h+27
    assert s.rem(P,G,h)==5*3**16*(h+6)
    R=s.rem(s.expand(s.rem(P,G,h)/5*s.diff(w,h)),G,h)
    T=s.rem(729*s.diff(P,h),G,h)
    assert s.Poly(G,h,modulus=5).is_irreducible
    assert all(not s.Poly(R*u+T,h,modulus=5).is_zero for u in range(1,5))
    tay=[]
    for i in range(1,9):
        r=s.rem(s.diff(P,h,i)/s.factorial(i),G,h)
        vv=min(2*v3(abs(int(a)))+3*k[0] for k,a in s.Poly(r,h).terms() if a)
        assert vv+8*i>34;tay.append([i,str(r),vv])
    return S1,S2,tay

def mod_allowed(p):
    vals=[];neg3=pow((-3)%p,(p-1)//2,p);pp=s.Poly(P,h,modulus=p)
    for r in range(p):
        f=s.Poly(Jnum-r*Jden,h,modulus=p);fs=f.factor_list()[1];ok=True
        for g,e in fs:
            if e!=1:continue
            d=g.degree();v=int(g.resultant(pp))%p
            if v and pow(v,(p-1)//2,p)==p-1 and (neg3==1 or d%2==0):ok=False;break
        if ok:vals.append(r)
    vals.append(p) # conservative for infinity; denominator test separate
    return vals

def outside_square(n,ss):
    n=abs(n)
    if not n:return True
    for p in ss:
        while n%p==0:n//=p
    return isqrt(n)**2==n

def main():
    S1,S2,tay=verify();print('S1',S1,'S2',S2,'Taylor bound',tay,flush=True)
    ps=[5]+[int(p) for p in s.primerange(7,102)]
    allowed={p:mod_allowed(p) for p in ps}
    (OUT/'branch_conditions.json').write_text(json.dumps({'S1':S1,'S2':S2,'Taylor2v3':tay,'allowed':allowed},indent=2)+'\n')
    # denominator restrictions are exact; sieve a positive linear branch value.
    H=5_000_000
    assert H<c//2
    # All relevant b have gcd(a,b)=1; b not divisible by 3,5 or prohibited split primes.
    good=[True]*(H+1);good[0]=False
    forbidden=[3,5]+[int(p) for p in s.primerange(7,H+1) if p%3==1 and p%5 in (2,3)]
    for p in forbidden:
        for b in range(p,H+1,p):good[b]=False
    ds=sorted(prod(p for p,k in zip(S1,bits) if k) for bits in product([0,1],repeat=len(S1)))
    inv={p:[pow(b,-1,p) if b else None for b in range(p)] for p in ps};aset={p:set(a) for p,a in allowed.items()};order=sorted(ps,key=lambda p:len(aset[p])/(p+1))
    counts=[0]*5;survive=[];residue_survivors=[]
    for d in ds:
        # a=d*x^2-c*b, nearest integer b is unique when H<c/2.
        for x in range(1,isqrt((c*H+H)//d)+1):
            z=d*x*x;b=(z+c//2)//c;a=z-c*b
            if not(1<=b<=H and -H<=a<=H):continue
            counts[0]+=1
            if gcd(a,b)!=1:continue
            counts[1]+=1
            if not good[b]:continue
            counts[2]+=1
            if any((a*inv[p][b%p]%p if b%p else p) not in aset[p] for p in order):continue
            counts[3]+=1;residue_survivors.append([a,b,d,x])
            if not outside_square(hom(Bcoeff,a,b),S2):continue
            counts[4]+=1;survive.append([a,b,d,x])
    print('H',H,'counts',counts,'survivors',survive,flush=True)
    (OUT/'branch_sieve.json').write_text(json.dumps({'height':H,'counts':counts,'survivors':survive,'residue_survivors':residue_survivors,'denominator_forbidden_count':len(forbidden)},indent=2)+'\n')
if __name__=='__main__':main()
