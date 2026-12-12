#!/usr/bin/env python3
"""Finite exact checks for the follow-up research packet (Python standard library)."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod
from random import Random


def subset_counts(xs):
    counts = Counter({0: 1})
    for x in xs:
        counts.update({s+x: c for s,c in list(counts.items())})
    return counts


def tagged(xs, target):
    L = sum(xs)+1
    pairs = [b for i,a in enumerate(xs,1) for b in (L*3**i,L*3**i+a)]
    return pairs, sum(pairs[::2])+target


def near_uniform_quarter(xs, target):
    b,t = tagged(xs,target)
    c = 4*t-sum(b)
    B = 10**6*4*t+1
    return [B+a for a in b+[c]+[0]*(2*len(xs)-1)], len(xs)*B+t


def near_uniform_partition(xs, target):
    A = sum(xs)
    target = max(target,A-target)
    b,t = tagged(xs,target)
    diff = 2*t-sum(b)
    if diff:
        U = sum(b)+1
        b += [U,U+diff]
    B = 10**6*sum(b)+1
    return [B+a for a in b], (2 if diff else 1)


def monodromy_instance(xs,target):
    b,t = tagged(xs,target)
    return b+[4*t-sum(b)],t


def phase_coeffs(xs):
    p = {0:(1,0)}
    for x in xs:
        q = p.copy()
        for s,(a,b) in p.items():
            c,d = q.get(s+x,(0,0))
            q[s+x] = (c-b,d+a)
        p=q
    return p


def cancellation_example():
    w = [3,1,1,1,10]
    total = sum(F(1,a) for a in w)
    coeff = F(0)
    for bits in product((0,1),repeat=len(w)):
        if sum(a*b for a,b in zip(w,bits))==3:
            k=sum(bits)
            assert k in (1,3)
            # i**k times the order-one factor i(2 sum_{S} 1/w - sum 1/w)/8
            coeff += (-1 if k==1 else 1)*(2*sum(F(b,a) for a,b in zip(w,bits))-total)/8
    assert phase_coeffs(w)[3]==(0,0) and coeff==F(2,3)
    return coeff


def exact_moments(b,M):
    a=[1]+[0]*M
    for w in b:
        a=[sum(comb(m,k)**2*w**(2*k)*a[m-k] for k in range(m+1)) for m in range(M+1)]
    return a


def convolution(a,b,M,p):
    return [sum(a[k]*b[m-k] for k in range(m+1) if k<len(a) and m-k<len(b))%p for m in range(M+1)]


def modular_moments(b,M,p):
    # Simple exact modular series oracle; deliberately uses schoolbook operations.
    y=[pow(factorial(k)**2,-1,p) for k in range(M+1)]
    c=[0]*(M+1)
    for k in range(1,M+1):
        c[k]=(k*y[k]-sum(j*c[j]*y[k-j] for j in range(1,k)))*pow(k,-1,p)%p
    g=[c[k]*sum(pow(w,2*k,p) for w in b)%p for k in range(M+1)]
    f=[1]
    for k in range(1,M+1):
        f.append(sum(j*g[j]*f[k-j] for j in range(1,k+1))*pow(k,-1,p)%p)
    return [f[k]*factorial(k)**2%p for k in range(M+1)]


def rank(A):
    A=[list(map(F,r)) for r in A]
    i=0
    for j in range(len(A[0])):
        p=next((p for p in range(i,len(A)) if A[p][j]),None)
        if p is None: continue
        A[i],A[p]=A[p],A[i]
        v=A[i][j]
        A[i]=[a/v for a in A[i]]
        for p in range(i+1,len(A)):
            v=A[p][j]
            if v: A[p]=[a-v*b for a,b in zip(A[p],A[i])]
        i+=1
        if i==len(A): break
    return i


def check_module(weights):
    g=sorted(Counter(weights).items())
    ns=[k for _,k in g]; ws=[a for a,_ in g]
    ks=list(product(*(range(n+1) for n in ns)))
    D=len(ks); pos={k:i for i,k in enumerate(ks)}
    A0=[[0]*D for _ in ks]
    for i,k in enumerate(ks):
        for j,(a,n) in enumerate(g):
            if k[j]<n:
                h=list(k); h[j]+=1; A0[i][pos[tuple(h)]]=(n-k[j])*a
            if k[j]>0:
                h=list(k); h[j]-=1; A0[i][pos[tuple(h)]]=k[j]*a
    lams=[sum((n-2*k)*a for n,k,a in zip(ns,h,ws)) for h in ks]
    q0=lams.count(0)
    ev=[i for i,k in enumerate(ks) if sum(k)%2==0]
    od=[i for i,k in enumerate(ks) if sum(k)%2==1]
    r=(D-q0)//2
    assert rank([[A0[i][j] for j in ev] for i in od])==r
    assert rank([[A0[i][j] for j in od] for i in ev])==r
    # A1 in A0 eigenbasis: diagonal -n/2 and one-count flips only.
    n=sum(ns)
    for i,k in enumerate(ks):
        for j in range(len(ns)):
            for step in (-1,1):
                h=list(k);h[j]+=step
                if 0<=h[j]<=ns[j]: assert lams[pos[tuple(h)]]!=lams[i]
    # Thus P_lambda A1 P_lambda = -n/2 P_lambda exactly, no off-diagonal collision.
    return D,q0,r,len(set(x for x in lams if x>0))


def main():
    rng=Random(20261212)
    for _ in range(64):
        xs=[rng.randrange(1,11) for _ in range(rng.randrange(1,5))]
        t=rng.randrange(sum(xs)+1)
        count=subset_counts(xs)[t]
        w,target=near_uniform_quarter(xs,t)
        assert subset_counts(w)[target]==count
        w,factor=near_uniform_partition(xs,t)
        assert len(set(w))==len(w) and sum(w)%2==0
        assert subset_counts(w)[sum(w)//2]==factor*count
        w,target=monodromy_instance(xs,t)
        assert len(set(w))==len(w) and len(w)%2==1
        assert 4*target==sum(w) and subset_counts(w)[target]==count
    print('64 exact subset-sum instances: quarter-target, distinct near-uniform balanced, odd monodromy reductions passed.')
    print('Hankel collision (3,1,1,1,10): leading coefficient 0; next coefficient',cancellation_example())
    for w in ([1,1],[1,2],[1,2,3],[1,1,1,1],[3,1,1,1,10],[1,2,4,7],[1,1,2,2,4]):
        D,q0,r,d=check_module(w)
        print(f'weights={w}: D={D}, q0={q0}, predicted width={r}, distinct positive frequencies={d}; parity ranks verified')
    for _ in range(24):
        w=[rng.randrange(1,20) for _ in range(rng.randrange(2,9))]
        M=12
        p=17
        P=p
        while P<=sum(w)**(2*M): P*=p
        assert modular_moments(w,M,P)==exact_moments(w,M)
    print('24 exact modular moment comparisons passed (no floating point).')
    print('These checks test finite algebra and reductions, not the differential-Galois or minimality proofs.')


if __name__=='__main__':
    main()
