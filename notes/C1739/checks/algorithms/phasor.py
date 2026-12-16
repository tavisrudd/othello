from fractions import Fraction as F
from math import factorial as f, comb
import itertools, random
from sympy import Matrix, Poly, symbols, primitive_root
def Aj(b,M):
    P=[F(1)]+[F(0)]*M
    for x in b: P=[sum(P[i]*F(x**(2*(j-i)),f(j-i)**2) for i in range(j+1)) for j in range(M+1)]
    return [int(P[j]*f(j)**2) for j in range(M+1)]
def brute(b,j):
    return sum((f(j)//__import__('math').prod(f(k) for k in ks))**2*__import__('math').prod(x**(2*k) for x,k in zip(b,ks)) for ks in itertools.product(range(j+1),repeat=len(b)) if sum(ks)==j)
print('moments',all(Aj((1,2,3),5)[j]==brute((1,2,3),j) for j in range(6)), Aj((1,2,3),2), Aj((1,4,4),2)[2],Aj((2,2,5),2)[2], Aj((1,1,1,3,10),2))
# minimal width mod p: existence of relation sum_{j<=b} P_j(m) M_{m+j}, deg<=d, on m=0..N
p=2**31-1
def rankmod(rows,nc):
    piv=0;rows=[r[:] for r in rows]
    for c in range(nc):
        i=next((i for i in range(piv,len(rows)) if rows[i][c]),None)
        if i is None: continue
        rows[piv],rows[i]=rows[i],rows[piv]; iv=pow(rows[piv][c],-1,p); R=[x*iv%p for x in rows[piv]]; rows[piv]=R
        for i in range(piv+1,len(rows)):
            t=rows[i][c]
            if t: rows[i]=[(x-t*y)%p for x,y in zip(rows[i],R)]
        piv+=1
    return piv
def exists(M,b,d):
    nc=(b+1)*(d+1); N=nc+12
    assert len(M)>N+b
    rows=[[pow(m+3,e,p)*M[m+j]%p for j in range(b+1) for e in range(d+1)] for m in range(N)]
    return rankmod(rows,nc)<nc
def width(b):
    from collections import Counter
    c=Counter(b); D=1
    for v in c.values(): D*=v+1
    q0=sum(sum((n-2*k)*a for (a,n),k in zip(c.items(),ks))==0 for ks in itertools.product(*[range(n+1) for n in c.values()]))
    return (D-q0)//2
for b in [(1,),(1,1),(1,2),(1,1,1),(1,1,2),(1,2,3),(1,2,4),(1,1,2,2),(1,1,1,3)]:
    r=width(b); dm=22 if r<=4 else 12
    M=[x%p for x in Aj(b,(r+2)*(dm+1)+30)]
    lo=exists(M,r-1,dm) if r>1 else False
    up=next((d for d in range(0,dm+1) if exists(M,r,d)),None)
    print(b,'claimed width',r,'width r-1 with degree',dm,'exists?',lo,'; width r min degree',up)
# multiplier divisibility and inverse
M=8;U=[F(1,f(j)**2) for j in range(M+1)];c=[F(0)]*(M+1)
for k in range(1,M+1): c[k]=U[k]-sum(F(i,k)*c[i]*U[k-i] for i in range(1,k))
print('C_j',[int(c[j]*f(j)**2) for j in range(1,7)])
