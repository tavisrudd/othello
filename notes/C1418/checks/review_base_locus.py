import itertools, sys
from fractions import Fraction
INF=5
chi={0:0,1:1,4:1,2:-1,3:-1}
S=[[0]*6 for _ in range(6)]
for i in range(6):
    for j in range(6):
        if i!=j: S[i][j]=1 if INF in (i,j) else chi[(i-j)%5]
TR=list(itertools.combinations(range(6),3))
sig={T:S[T[0]][T[1]]*S[T[1]][T[2]]*S[T[2]][T[0]] for T in TR}
assert all(sig[T]==-sig[tuple(sorted(set(range(6))-set(T)))] for T in TR); print("sigma(T^c)=-sigma(T): OK")
def sqrt5(p):
    return [a for a in range(p) if a*a%p==5%p]
def pts(p):
    for lead in range(5):
        for rest in itertools.product(range(p),repeat=4-lead):
            y=(0,)*lead+(1,)+rest
            yield y+((-sum(y))%p,)
def grads(xv,p):
    gs=[3*v*v%p for v in xv]
    gc=[0]*6
    for T in TR:
        a,b,c=T; s=sig[T]
        gc[a]+=s*xv[b]*xv[c]; gc[b]+=s*xv[a]*xv[c]; gc[c]+=s*xv[a]*xv[b]
    return gs,[g%p for g in gc]
def sv(xv,p): return sum(v**3 for v in xv)%p
def cv(xv,p): return sum(sig[T]*xv[T[0]]*xv[T[1]]*xv[T[2]] for T in TR)%p
for p in [int(a) for a in sys.argv[1:]]:
    for r in sqrt5(p):
        n=0; onS=0; onC=0
        for xv in pts(p):
            gs,gc=grads(xv,p)
            g=[(5*gs[i]+3*r*gc[i])%p for i in range(6)]
            if all((gi-g[5])%p==0 for gi in g):
                n+=1; onS+= sv(xv,p)==0; onC+= cv(xv,p)==0
        print(f"p={p} r={r}: sing pts of 5s+3rc = {n}; of these on X_s: {onS}, on X_c: {onC}")
