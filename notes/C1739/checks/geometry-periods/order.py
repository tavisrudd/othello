# minimal ODE order of G(s)=sum M_k s^{-k-1} for fixed masses, mod p guess; t=1/s, theta form
import sys
p=2147483629
import numpy as np
def moments(ms,K):
    # M_k/(k!)^2 = coefficients of product of sum (m^2 u)^k/(k!)^2
    inv=[0,1]
    for i in range(2,K+1): inv.append((p-p//i)*inv[p%i]%p)
    f=[1];
    for i in range(1,K+1): f.append(f[-1]*inv[i]%p)
    F=[1]+[0]*K
    for m in ms:
        g=[f[k]*f[k]%p*pow(m*m,k,p)%p for k in range(K+1)]
        F=[sum(F[i]*g[k-i] for i in range(k+1))%p for k in range(K+1)]
    r=[];fa=1
    for k in range(K+1):
        if k: fa=fa*k%p
        r.append(F[k]*fa%p*fa%p)
    return r
def nullity(A):
    A=A.copy();r=0;n,m=A.shape
    for c in range(m):
        nz=np.nonzero(A[r:,c])[0]
        if len(nz)==0: continue
        k=r+nz[0]; A[[r,k]]=A[[k,r]]
        A[r]=A[r]*pow(int(A[r,c]),p-2,p)%p
        rows=r+1+np.nonzero(A[r+1:,c])[0]
        A[rows]=(A[rows]-(A[rows,c][:,None]*A[r][None,:])%p)%p
        r+=1
        if r==n: break
    return m-r
def test(M,r,D):
    U=(r+1)*(D+1);R=U+30
    A=np.zeros((R,U),dtype=np.int64)
    for k in range(R):
        for i in range(min(D,k)+1):
            b=M[k-i]
            for j in range(r+1): A[k,i*(r+1)+j]=b*pow(k-i,j,p)%p
    return nullity(A)
for ms,d in(((1,2,3),2),((1,2,3,4),6),((1,2,3,5),6),((1,1,3,5),5),((1,1,3,3),4),((1,1,1,2),4),((1,1,1,1),3)):
    M=moments(ms,700)
    Ds=[]
    for r in range(max(1,d-1),d+1):
        hit=None
        for D in range(2,80 if r<d else 80,3 if r==d else 13):
            if (r+1)*(D+1)+30>640: break
            last=D
            if test(M,r,D): hit=D;break
        Ds.append((r,hit,last))
    print(ms,'claimed',d,'(order, first degree with ODE, max degree tried):',Ds,flush=True)
