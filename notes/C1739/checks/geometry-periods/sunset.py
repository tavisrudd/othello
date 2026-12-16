import itertools, sympy as sp, numpy as np, sys
from math import prod, comb
def chi(x): return prod(i+1 for i in x)-2*prod(x)+prod(i-1 for i in x)
def gram(n):
    h=n-2; sg=(-1)**(h*(h+1)//2)
    S=list(itertools.product((0,1),repeat=n))
    return S,[[sg*chi([q-p for p,q in zip(a,b)]) for b in S] for a in S]
def snf_diag(M):
    from sympy.matrices.normalforms import smith_normal_form
    return M
def lattice_basis(rows):
    # integer row HNF, python ints
    A=[r[:] for r in rows]; m=len(A[0]); r=0; piv=[]
    for c in range(m):
        while True:
            nz=[i for i in range(r,len(A)) if A[i][c]]
            if not nz: break
            k=min(nz,key=lambda i:abs(A[i][c])); A[r],A[k]=A[k],A[r]
            done=True
            for i in range(r+1,len(A)):
                if A[i][c]:
                    q=A[i][c]//A[r][c]; A[i]=[x-q*y for x,y in zip(A[i],A[r])]
                    if A[i][c]: done=False
            if done: break
        if r<len(A) and A[r][c]: piv.append(c); r+=1
        if r==len(A): break
    return A[:r],piv
def smith(M):
    A=[r[:] for r in M]; n=len(A); d=[]
    while A and any(any(r) for r in A):
        i,j=min(((i,j) for i in range(len(A)) for j in range(len(A[0])) if A[i][j]),key=lambda t:abs(A[t[0]][t[1]]))
        A[0],A[i]=A[i],A[0]
        for r in A: r[0],r[j]=r[j],r[0]
        while True:
            p=A[0][0]; ok=True
            for i in range(1,len(A)):
                q=A[i][0]//p
                if q: A[i]=[x-q*y for x,y in zip(A[i],A[0])]
                if A[i][0]: A[0],A[i]=A[i],A[0]; ok=False; break
            if not ok: continue
            for j in range(1,len(A[0])):
                q=A[0][j]//p
                if q:
                    for r in A: r[j]-=q*r[0]
                if A[0][j]:
                    for r in A: r[0],r[j]=r[j],r[0]
                    ok=False;break
            if not ok: continue
            bad=[(i,j) for i in range(1,len(A)) for j in range(1,len(A[0])) if A[i][j]%p]
            if bad: A[0]=[x+y for x,y in zip(A[0],A[bad[0][0]])]; continue
            break
        d.append(abs(A[0][0])); A=[r[1:] for r in A[1:]]
    return d
if __name__=="__main__":
  for n in (3,4,5,6,7):
    S,G=gram(n)
    sym=all(G[i][j]==(-1)**n*G[j][i] for i in range(len(S)) for j in range(len(S)))
    B,piv=lattice_basis(G)
    d=2**n-comb(n+1,(n+1)//2)
    # gram on L: need basis in terms of S: augment
    N=len(S); aug=[G[i]+[int(i==j) for j in range(N)] for i in range(N)]
    H,_=lattice_basis([r for r in aug]); H=[r for r in H if any(r[:N])]
    C=[r[N:] for r in H]
    Gs=sp.Matrix(C)*sp.Matrix(G)*sp.Matrix(C).T
    inv=smith([list(map(int,Gs.row(i))) for i in range(Gs.rows)])
    disc=prod(inv)
    f=1
    if n%2:
        for k in range((n-3)//2+1):
            for i in range(k+1): f*=((k+2-i)*(k+1-i))**(comb(n,i)-(comb(n,i-1) if i else 0))
    extra=''
    if n%2==0:
        ev=np.linalg.eigvalsh(np.array(Gs.tolist(),float)); extra='signature %d,%d'%((ev>0).sum(),(ev<0).sum())
    print(n,'parity ok',sym,'rank',len(B),'d',d,'disc',disc,'claimed index^2',f*f if n%2 else '-',inv if n<7 else '',extra,flush=True)
