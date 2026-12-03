# Test: [H_4:P_4] = p^{min pendant arm} for four lattices in Q_p^2 (Bruhat-Tits tree)
import random, itertools
from fractions import Fraction as Fr
from math import gcd
def vp(x,p):
    x=Fr(x)
    if x==0: return 10**9
    n,d=x.numerator,x.denominator; v=0
    while n%p==0: n//=p; v+=1
    while d%p==0: d//=p; v-=1
    return v
def det2(a,b): return a[0]*b[1]-a[1]*b[0]
def cols(A): return [(A[0][0],A[1][0]),(A[0][1],A[1][1])]
def dist(A,B,p):
    # X = A^{-1} B
    da=Fr(det2(*cols(A)))
    inv=[[Fr(A[1][1])/da,Fr(-A[0][1])/da],[Fr(-A[1][0])/da,Fr(A[0][0])/da]]
    X=[[sum(inv[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    dx=X[0][0]*X[1][1]-X[0][1]*X[1][0]
    return vp(dx,p)-2*min(vp(X[i][j],p) for i in range(2) for j in range(2))
def gcdl(xs):
    g=0
    for x in xs: g=gcd(g,abs(x))
    return g
def lattice_covol(vecs):
    # vecs rational 2-vectors; covol of Z-span = gcd of 2x2 minors (after common denom)
    D=1
    for v in vecs:
        for c in v: D=D*Fr(c).denominator//gcd(D,Fr(c).denominator)
    iv=[(int(v[0]*D),int(v[1]*D)) for v in vecs]
    g=gcdl([det2(a,b) for a,b in itertools.combinations(iv,2)])
    return Fr(g,D*D)
def index_HP(Ls):
    bs=[cols(L) for L in Ls]
    F=lambda w: det2(w[0],w[1])*det2(w[2],w[3])
    G=lambda w: det2(w[0],w[2])*det2(w[1],w[3])
    M=[]
    for w in itertools.product(*bs):
        M.append((F(w),G(w)))
    covM=lattice_covol(M)
    g=lambda i,j: gcdl([det2(a,b) for a in bs[i] for b in bs[j]])
    P=[(Fr(1,g(0,1)*g(2,3)),Fr(0)),(Fr(0),Fr(1,g(0,2)*g(1,3))),(Fr(-1,g(0,3)*g(1,2)),Fr(1,g(0,3)*g(1,2)))]
    return lattice_covol(P)*covM
random.seed(1)
bad=0; tot=0; hist={}
for p in (2,3,5):
    for trial in range(1500):
        Ls=[]
        for i in range(4):
            a=random.randint(0,4); b=random.randint(0,4); x=random.randrange(p**b)
            Ls.append([[p**a,x],[0,p**b]])
        d=[[dist(Ls[i],Ls[j],p) for j in range(4)] for i in range(4)]
        rho=[min((d[i][j]+d[i][k]-d[j][k])//2 for j,k in itertools.combinations([t for t in range(4) if t!=i],2)) for i in range(4)]
        idx=index_HP(Ls)
        assert idx.denominator==1
        e=vp(idx,p) if idx!=1 else 0
        tot+=1
        if e!=min(rho): bad+=1; 
        hist[(e,min(rho))]=hist.get((e,min(rho)),0)+1
print("trials",tot,"mismatches",bad)
print(sorted(hist.items())[:12])
# internal edge length l = (d13+d24-d12-d34)/2 for best split; count cases with l>0 and min rho>0
random.seed(2); cnt=0; ok=0
for p in (2,3):
    for trial in range(3000):
        Ls=[]
        for i in range(4):
            a=random.randint(0,5); b=random.randint(0,5); x=random.randrange(p**b)
            Ls.append([[p**a,x],[0,p**b]])
        d=[[dist(Ls[i],Ls[j],p) for j in range(4)] for i in range(4)]
        sums=sorted([d[0][1]+d[2][3],d[0][2]+d[1][3],d[0][3]+d[1][2]])
        l=(sums[2]-sums[0])//2
        rho=[min((d[i][j]+d[i][k]-d[j][k])//2 for j,k in itertools.combinations([t for t in range(4) if t!=i],2)) for i in range(4)]
        if l>0 and min(rho)>0:
            cnt+=1; idx=index_HP(Ls); e=vp(idx,p) if idx!=1 else 0
            ok+= (e==min(rho))
print("cases with internal edge>0 and 4 leaves:",cnt,"matching:",ok)
# Example trivalent
T=[[[2,0],[0,1]],[[1,0],[1,2]],[[1,0],[0,4]],[[1,0],[2,4]]]
print("trivalent index",index_HP(T))
