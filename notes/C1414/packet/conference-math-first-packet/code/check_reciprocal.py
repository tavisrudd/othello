#!/usr/bin/env python3
import itertools as it
import json
from collections import Counter
from functools import lru_cache
from pathlib import Path
import numpy as np
from paley_base import paley_square, binary_census

PRIME = 1_000_000_007

def rank_mod(A):
    A = [[int(v) % PRIME for v in row] for row in A]
    r = 0
    for j in range(len(A[0])):
        k = next((i for i in range(r, len(A)) if A[i][j]), None)
        if k is None:
            continue
        A[r], A[k] = A[k], A[r]
        u = pow(A[r][j], -1, PRIME)
        row = [v*u % PRIME for v in A[r][j:]]
        for i in range(r+1, len(A)):
            c = A[i][j]
            if c:
                A[i][j:] = [(a-c*b) % PRIME for a,b in zip(A[i][j:], row)]
        r += 1
        if r == len(A):
            break
    return r

def canonical(W):
    return tuple(sorted(tuple(int(v) for v in w*w[np.flatnonzero(w)[0]]) for w in W))

def binary_tori(C, X, s):
    n = len(C)
    full = (1 << n)-1
    allx = np.concatenate([X,-X])
    tori = {1:set(),2:set(),3:set()}
    histogram = None
    witnesses = {}
    for x in X:
        S = {sum(1<<i for i,v in enumerate(y != x) if v) for y in allx}-{0}
        @lru_cache(None)
        def partitions(mask):
            if not mask:
                return ((),)
            first = mask & -mask
            return tuple((b,)+p for b in sorted(S) if b&first and b&mask == b for p in partitions(mask^b))
        P = partitions(full)
        hist = Counter(tuple(sorted(b.bit_count() for b in p)) for p in P)
        if histogram is None:
            histogram = hist
        assert histogram == hist
        maximal = [p for p in P if len(p)>=2 and all(len(partitions(b))==1 for b in p)]
        mh = Counter(tuple(sorted(b.bit_count() for b in p)) for p in maximal)
        assert mh == (Counter({(4,6):5}) if s==3 else Counter({(12,14):30,(6,10,10):36,(6,6,6,8):20}))
        for p in maximal:
            W = np.array([x*np.array([(b>>i)&1 for i in range(n)]) for b in p])
            assert np.array_equal(W@C,s*W)
            k = len(p)-1
            key = canonical(W)
            tori[k].add(key)
            if key not in witnesses:
                witnesses[key] = tuple(sorted(b.bit_count() for b in p))
    M = C-s*np.eye(n,dtype=np.int64)
    ranks = Counter()
    for k, keys in tori.items():
        for W in keys:
            z = np.array([1,2,3,5][:len(W)]) @ np.array(W)
            assert np.all(z != 0) and np.array_equal(M@z,np.zeros(n,dtype=np.int64))
            bound = n-rank_mod(np.concatenate([M,M*z[None,:]**2]))-1
            ranks[(k,witnesses[W],bound)] += 1
            if k in (1,3):
                assert bound == k
    return tori, histogram, ranks

def projective_generators(p,C):
    d = next(a for a in range(2,p) if pow(a,(p-1)//2,p) == p-1)
    F = list(it.product(range(p),repeat=2))
    zero,one=(0,0),(1,0)
    def add(x,y): return tuple((a+b)%p for a,b in zip(x,y))
    def mul(x,y): return ((x[0]*y[0]+d*x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
    def inv(x): return next(y for y in F if mul(x,y)==one)
    squares={mul(x,x) for x in F if x!=zero}
    def chi(x): return 1 if x in squares else -1 if x!=zero else 0
    V=[(one,zero)]+[(x,one) for x in F]
    index={v:i for i,v in enumerate(V)}
    gens=[(one,(1,0),zero,one),(one,(0,1),zero,one),(zero,((-1)%p,0),one,zero)]
    for a,b,c,d0 in gens:
        perm=[]; sign=[]
        for x,y in V:
            u,v=add(mul(a,x),mul(b,y)),add(mul(c,x),mul(d0,y))
            sc=u if v==zero else v
            w=(one,zero) if v==zero else (mul(u,inv(v)),one)
            perm.append(index[w]); sign.append(chi(sc))
        perm,sign=np.array(perm),np.array(sign)
        assert np.array_equal(C[np.ix_(perm,perm)],sign[:,None]*C*sign[None,:])
        yield perm,sign

def polygon_components(C, classes, tori):
    M=C-5*np.eye(len(C),dtype=np.int64)
    W=np.array([np.r_[1,(classes[0]==i).astype(int)] for i in range(5)])
    assert np.array_equal(W@M,np.zeros_like(W))
    u=np.array([1,2,-2,3,-3]); z=u@W
    from fractions import Fraction
    assert sum(u)==1 and sum(Fraction(1,int(v)) for v in u)==1
    assert len(C)-rank_mod(np.concatenate([M,M*z[None,:]**2]))-1==3
    seed=canonical(W)
    todo=[seed]; seen={seed}; gens=list(projective_generators(5,C))
    while todo:
        A=np.array(todo.pop())
        for perm,sign in gens:
            B=np.empty_like(A); B[:,perm]=A*sign
            key=canonical(B)
            if key not in seen:
                seen.add(key); todo.append(key)
    embedded=set()
    incidence=Counter()
    for W0 in seen:
        A=np.array(W0)
        ap=int(np.flatnonzero(np.all(A!=0,axis=0))[0])
        A=A*A[:,ap:ap+1]
        assert np.all(A[:,ap]==1)
        assert np.all(np.count_nonzero(A,axis=1)==6)
        assert np.all(np.count_nonzero(A,axis=0)[np.arange(26)!=ap]==1)
        for i in range(5):
            b,c,d,e=[j for j in range(5) if j!=i]
            for (j,k),(l,m) in (((b,c),(d,e)),((b,d),(c,e)),((b,e),(c,d))):
                key=canonical([A[i],A[j]-A[k],A[l]-A[m]])
                embedded.add(key); incidence[key]+=1
    assert embedded==tori[2]
    assert set(incidence.values())=={1}
    return seen,embedded

def main():
    import math
    assert all(PRIME % i for i in range(2, math.isqrt(PRIME)+1))
    output={}
    for s in (3,5):
        C,classes=paley_square(s); X=binary_census(C,s); n=len(C)
        assert len(X)==(6 if s==3 else 130)
        i,j=np.triu_indices(n); B=X[:,i]*X[:,j]
        r=rank_mod(B)
        assert r==(n//2)*(n//2+1)//2-n+1
        if s==3:
            G=X@X.T
            assert np.all(np.diag(G)==10) and np.all(np.abs(G[np.triu_indices(6,1)])==2)
            signs=np.r_[1,-G[0,1:]//2]
            assert np.array_equal(signs[:,None]*G*signs[None,:],12*np.eye(6,dtype=int)-2*np.ones((6,6),dtype=int))
        tori,hist,ranks=binary_tori(C,X,s)
        row={'binary_points':len(X),'binary_gram_linear_rank':r,'partition_counts_per_binary':{str(k):v for k,v in sorted(hist.items())},'global_maximal_binary_tori':{str(k):len(v) for k,v in tori.items()},'tangent_upper_bounds':{str(k):v for k,v in sorted(ranks.items())}}
        if s==5:
            polys,embedded=polygon_components(C,classes,tori)
            assert [len(tori[k]) for k in (1,2,3)]==[1950,1170,325]
            assert len(polys)==78
            row.update(polygon_components=len(polys),two_tori_in_polygon_components=len(embedded),certified_component_lower_bound=len(tori[1])+len(tori[3])+len(polys))
        print(json.dumps(row,indent=2),flush=True);output[str(n)]=row
    dest=Path(__file__).resolve().parent.parent/'results'/'reciprocal.json'
    dest.write_text(json.dumps(output,indent=2)+'\n')

if __name__=='__main__': main()
