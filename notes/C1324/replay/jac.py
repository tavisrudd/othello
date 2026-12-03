import random, itertools
from fractions import Fraction as Fr
exec(open('gale.py').read().split('random.seed(5)')[0])
def rank(rows):
    M=[list(r) for r in rows]; rk=0; ncol=len(M[0])
    for c in range(ncol):
        piv=next((r for r in range(rk,len(M)) if M[r][c]!=0),None)
        if piv is None: continue
        M[rk],M[piv]=M[piv],M[rk]
        for r in range(len(M)):
            if r!=rk and M[r][c]!=0:
                f=M[r][c]/M[rk][c]; M[r]=[a-f*b for a,b in zip(M[r],M[rk])]
        rk+=1
    return rk
random.seed(7)
for m in (2,3,4):
    n=2*m; W=words(n)
    v=[[Fr(random.randint(-6,6)) for _ in range(m)] for _ in range(n)]
    J=[]
    for i in range(n):
        for j in range(m):
            vv=[r[:] for r in v]; vv[i]=[Fr(int(k==j)) for k in range(m)]
            J.append([alpha(vv,w) for w in W])
    print("m",m,"rank of differential of alpha (affine cone dim):",rank(J),"expected min((m-1)^2+1, C_m)")
# m=3: invariant I(v) and I(v^perp)
m=3; v=[[Fr(random.randint(-6,6)) for _ in range(m)] for _ in range(6)]
def D(vv,I): return det([vv[i] for i in I])
def Inv(vv):
    num=D(vv,(0,1,2))*D(vv,(0,3,4))*D(vv,(1,3,5))*D(vv,(2,4,5))
    den=D(vv,(0,1,3))*D(vv,(0,2,4))*D(vv,(1,2,5))*D(vv,(3,4,5))
    return num/den
print("I(v)=",Inv(v)," I(v)*I(gale v)=",Inv(v)*Inv(gale(v,3)))
