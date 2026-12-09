#!/usr/bin/env python3
"""Exact tensor span calculation; not a cycle evaluation. Requires NumPy."""
from itertools import product, combinations
from pathlib import Path
import json
import numpy as np

labels=(5,0,1,4,2,3)
def mobius(a,b,c,d,x):
    if x==5: return 5 if c==0 else a*pow(c,-1,5)%5
    e=(c*x+d)%5
    return 5 if e==0 else (a*x+b)*pow(e,-1,5)%5
G=sorted({tuple(labels.index(mobius(a,b,c,d,x)) for x in labels)
          for a,b,c,d in product(range(5),repeat=4) if (a*d-b*c)%5 in (1,4)})
assert len(G)==60
P2=list(combinations(range(5),2));P3=list(combinations(range(5),3));idx3={t:i for i,t in enumerate(P3)}
D=np.zeros(100,dtype=np.int64)
def sign(seq):return (-1)**sum(a>b for i,a in enumerate(seq) for b in seq[i+1:])
for i,I in enumerate(P3):
    for j,J in enumerate(P2):
        if set(I).isdisjoint(J):D[10*i+j]=sign(I+J)

def star(g):
    v=np.eye(6,dtype=np.int64)[:5];return np.stack([v[:,g[i]]-v[:,g[5]] for i in range(5)],axis=1)
def inverse(g):return tuple(g.index(i) for i in range(6))
def det2(A,I,J):return A[I[0],J[0]]*A[I[1],J[1]]-A[I[0],J[1]]*A[I[1],J[0]]
def ext(A,k):
    C=P2 if k==2 else P3
    if k==2:return np.array([[det2(A,I,J) for J in C] for I in C],dtype=np.int64)
    def d3(I,J):
        a,b,c=I;u,v,w=J
        return A[a,u]*det2(A,(b,c),(v,w))-A[a,v]*det2(A,(b,c),(u,w))+A[a,w]*det2(A,(b,c),(u,v))
    return np.array([[d3(I,J) for J in C] for I in C],dtype=np.int64)
# Integral matrices; no numerical determinants.
AVG=sum(np.kron(ext(star(g),3),ext(star(g),2)) for g in G)
assert np.array_equal(AVG@AVG,60*AVG)
assert np.array_equal(AVG@D,60*D)
K6=6*np.eye(5,dtype=np.int64)-np.ones((5,5),dtype=np.int64)

def rows(q,l):
    raw={}
    for h in G:
        A=star(inverse(h));M=(q*K6@A.T+A@K6)%l
        V=-ext(M,2)%l
        for i in range(5):
            v=np.zeros(100,dtype=np.int64)
            for j,J in enumerate(P2):
                if i in J:continue
                k=idx3[tuple(sorted((i,)+J))]
                v[10*k:10*k+10]=sign((i,)+J)*V[j,:]
            raw[h,i]=(AVG@v)%l
    # Apply c in group algebra. Common factor 60, and denominators 6^2 are units.
    def cm(h):return 60*(h==tuple(range(6)))-(1+5*(sum(h[i]==i for i in range(6))-1))
    def compose(a,b):return tuple(a[b[i]] for i in range(6))
    return np.stack([sum(cm(h)*raw[compose(h,g),i] for h in G)%l for g in G for i in range(5)])

def echelon(R,l):
    B={}
    for v in R:
        v=np.asarray(v,dtype=np.int64).copy()%l
        for j,b in sorted(B.items()):v=(v-v[j]*b)%l
        nz=np.flatnonzero(v)
        if len(nz):
            j=int(nz[0]);B[j]=(v*pow(int(v[j]),-1,l))%l
    return B

def status(q,l):
    R=rows(q,l); B=echelon(R,l);C=echelon(list(R)+[D],l)
    return {'ell':l,'q_mod_ell':q%l,'invariant_dim':len(echelon(AVG.T,l)),'rank':len(B),'contains_D':len(B)==len(C)}

if __name__=='__main__':
    results=[status(q,l) for l in [7,17,29] for q in range(1,l)]
    print('Invariance, row ranks and graph span:')
    for l in [7,17,29]:
        R=[r for r in results if r['ell']==l];print(l,[(r['q_mod_ell'],r['rank'],r['contains_D']) for r in R])
    print('p=43, ell=17:',status(43,17),'quadratic field:',status(43**2,17))
    assert all(next(r for r in results if r['ell']==7 and r['q_mod_ell']==q)['contains_D']==ok for q,ok in [(2,True),(6,True),(3,False),(5,False)])
    assert next(r for r in results if r['ell']==29 and r['q_mod_ell']==71%29)['contains_D']
    (Path(__file__).parent/'results'/'tensor.json').write_text(json.dumps(results,indent=2)+'\n')
