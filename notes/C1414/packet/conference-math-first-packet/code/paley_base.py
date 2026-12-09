#!/usr/bin/env python3
import itertools as it
import json
import math
from collections import Counter
from functools import lru_cache
import numpy as np


def paley_square(p):
    d = next(a for a in range(2, p) if pow(a, (p-1)//2, p) == p-1)
    F = list(it.product(range(p), repeat=2))
    def mul(x,y):
        a,b=x; c,e=y
        return ((a*c+d*b*e)%p,(a*e+b*c)%p)
    squares={mul(x,x) for x in F if x!=(0,0)}
    def diff(x,y):return ((x[0]-y[0])%p,(x[1]-y[1])%p)
    def chi(x):return 0 if x==(0,0) else 1 if x in squares else -1
    C=np.ones((p*p+1,p*p+1),dtype=np.int64); C[0,0]=0
    C[1:,1:]=[[chi(diff(x,y)) for y in F] for x in F]
    assert np.array_equal(C@C,p*p*np.eye(len(C),dtype=np.int64))
    directions=[(1,a) for a in range(p)]+[(0,1)]
    classes=[]
    for a,b in directions:
        if chi((a,b))==1:classes.append(np.array([(a*y-b*x)%p for x,y in F]))
    assert len(classes)==(p+1)//2
    return C,classes


def paley_prime(p):
    squares={a*a%p for a in range(1,p)}
    C=np.ones((p+1,p+1),dtype=np.int64); C[0,0]=0
    C[1:,1:]=[[0 if x==y else 1 if (x-y)%p in squares else -1 for y in range(p)] for x in range(p)]
    assert np.array_equal(C@C,p*np.eye(p+1,dtype=np.int64))
    return C


def constructed(p,C,classes):
    xs=[]
    for labels in classes:
        for plus in it.combinations(range(p),(p+1)//2):
            u=-np.ones(p,dtype=np.int64); u[list(plus)]=1
            xs.append(np.r_[1,u[labels]])
    X=np.array(xs)
    assert len(set(map(tuple,X)))==len(X)
    assert np.array_equal(X@C,p*X)
    assert np.array_equal(p*X.T@X,len(X)*(p*np.eye(len(C),dtype=np.int64)+C))
    return X


def binary_census(C,s):
    n=len(C); A=C-s*np.eye(n,dtype=np.int64); m=(n-1)//2
    def bits(k):return np.array(list(it.product((-1,1),repeat=k)),dtype=np.int64)
    U,V=bits(m),bits(n-1-m)
    L=U@A[:,1:1+m].T; R=V@A[:,1+m:].T
    assert np.abs(L).max()<128 and np.abs(R+A[:,0]).max()<128
    table={}
    for i,row in enumerate(L):table.setdefault(row.astype(np.int8).tobytes(),[]).append(i)
    X=[]
    for j,row in enumerate(-R-A[:,0]):
        for i in table.get(row.astype(np.int8).tobytes(),[]):X.append(np.r_[1,U[i],V[j]])
    X=np.array(X)
    assert np.array_equal(X@C,s*X)
    return X


def exact_rank(A):
    n,m=A.shape; P=(1<<127)-1
    norm2=max((sum(int(x)**2 for x in r) for r in A),default=0)
    assert max(1,norm2)**min(n,m)<P*P
    B=[[int(x)%P for x in row] for row in A]; k=0
    for j in range(m):
        i=next((i for i in range(k,n) if B[i][j]),None)
        if i is None:continue
        B[k],B[i]=B[i],B[k]; inv=pow(B[k][j],-1,P)
        row=[(v*inv)%P for v in B[k][j:]]
        for i in range(k+1,n):
            c=B[i][j]
            if c:B[i][j:]=[(v-c*w)%P for v,w in zip(B[i][j:],row)]
        k+=1
        if k==n:break
    return k


def cuts(C,s,X):
    n=len(C)
    @lru_cache(None)
    def info(S):
        T=tuple(i for i in range(n) if i not in S)
        AS=C[np.ix_(S,S)]-s*np.eye(len(S),dtype=np.int64)
        AT=C[np.ix_(T,T)]-s*np.eye(len(T),dtype=np.int64)
        a=len(S)-exact_rank(AS); b=len(T)-exact_rank(AT)
        assert a>0 and b>0
        return len(S),a,b,a+b-1
    counts=Counter()
    for x,y in it.combinations(X,2):
        S=tuple(np.flatnonzero(x!=y)); T=tuple(np.flatnonzero(x==y))
        counts[info(min((S,T),key=lambda z:(len(z),z)))]+=1
    return {'pair_types':[{'small_cut':k,'dim_pos_supported_small':a,'dim_pos_supported_large':b,'quotient_tangent_nullity':d,'pairs':v} for (k,a,b,d),v in sorted(counts.items())], 'distinct_cached_cuts':info.cache_info().misses}


def defect_and_response(C):
    n=len(C); edges=list(it.combinations(range(n),2)); T=math.comb(n,3)
    def triangles(A):return sum(int(A[i,j]*A[j,k]*A[k,i]) for i,j,k in it.combinations(range(n),3))
    def m(A):return A*(A@A)
    def count_aligned(A):
        v=0
        for S in it.combinations(range(n),4):
            a=[int(A[i,j]*A[j,k]*A[k,i]) for i,j,k in it.combinations(S,3)]
            v+=len(set(a))==1
        return v
    E=-triangles(C); assert E==0
    outcomes=Counter(); oriented=Counter()
    for i,j in edges:
        F=C.copy(); F[i,j]*=-1; F[j,i]*=-1
        assert -triangles(F)==E
        for k,l in edges:
            if (i,j)>=(k,l):continue
            B=F.copy(); B[k,l]*=-1; B[l,k]*=-1
            outcomes[-triangles(B)-E]+=1
        defect=sum(int(m(F)[a,b])**2 for a,b in edges)
        assert defect==8*(n-2)
    for S in it.combinations(range(n),4):
        a=[int(C[i,j]*C[j,k]*C[k,i]) for i,j,k in it.combinations(S,3)]
        if len(set(a))==1:oriented[a[0]]+=1
    for seed in range(20):
        rng=np.random.default_rng(seed); A=np.triu(rng.choice([-1,1],(n,n)),1); A=A+A.T
        defect=sum(int(m(A)[i,j])**2 for i,j in edges)
        assert defect==16*count_aligned(A)+math.comb(n,2)*(n-2)-4*math.comb(n,4)
    return dict(two_flip_energy_change_unnormalized=dict(sorted(outcomes.items())), aligned_by_sign=dict(oriented), total_triangles=T)


def spectrum(C):
    n=len(C); m=n//2; e=list(it.combinations(range(n),2)); J=np.zeros((len(e),len(e)),dtype=np.int64)
    for j,(k,l) in enumerate(e):
        H=np.zeros_like(C); H[k,l]=H[l,k]=1; B=C@H+H@C
        J[:,j]=[B[a,b] for a,b in e]
    J2=J@J; I=np.eye(len(e),dtype=np.int64)
    assert not np.any(J@(J2-2*n*I)@(J2-4*(n-1)*I))
    b=m*(m+1)//2-n; a=n-1; c=m*m+2-n
    assert 2*a+2*b+c==len(e)
    # The five distinct candidate eigenvalues are separated by the first five moments.
    for r in range(5):
        exp=len(e) if r==0 else 0 if r%2 else 2*a*(2*n)**(r//2)+2*b*(4*(n-1))**(r//2)
        assert int(np.trace(np.linalg.matrix_power(J,r)))==exp
    return {'zero':c,'each_sign_sqrt_2n':a,'each_sign_2sqrt_n_minus_1':b}


def main():
    res={}
    C=paley_prime(5); res['6']={'social':defect_and_response(C),'jacobian':spectrum(C)}
    for p in (3,5,7):
        C,classes=paley_square(p); X=constructed(p,C,classes); n=len(C)
        out={'constructed_binary':len(X),'rank':n//2,'constructed_tight_frame':True}
        if p<=5:
            Y=binary_census(C,p); out.update(binary_census=len(Y), all_binary_tight_frame=bool(np.array_equal(p*Y.T@Y,len(Y)*(p*np.eye(n,dtype=np.int64)+C))),cuts=cuts(C,p,Y),jacobian=spectrum(C))
            if p==3:out['social']=defect_and_response(C)
            np.savez_compressed(f'results/paley_{n}.npz',C=C,binary=Y,constructed=X)
        res[str(n)]=out
        print(n,out,flush=True)
    with open('results/audit.json','w') as f:json.dump(res,f,indent=2)

if __name__=='__main__':main()
