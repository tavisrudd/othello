# Shared model: transitive A5 = PSL(2,5) on P^1(F5) = {0..4, inf=5}; Paley conference two-graph.
import itertools, sympy as sp
INF=5
def mob(a,b,c,d):
    def f(z):
        if z==INF: return INF if c%5==0 else (a*pow(c,-1,5))%5
        den=(c*z+d)%5
        if den==0: return INF
        return ((a*z+b)*pow(den,-1,5))%5
    return tuple(f(z) for z in range(6))
def closure(gens):
    idp=tuple(range(6)); S={idp}; fr=[idp]
    while fr:
        nf=[]
        for g in fr:
            for h in gens:
                k=tuple(h[g[i]] for i in range(6))
                if k not in S: S.add(k); nf.append(k)
        fr=nf
    return S
G=closure([mob(1,1,0,1),mob(4,0,0,1),mob(0,4,1,0)])   # z+1, 4z, -1/z
N=closure([mob(1,1,0,1),mob(2,0,0,1),mob(0,4,1,0)])
assert len(G)==60 and len(N)==120
TAU=mob(2,0,0,1); assert TAU not in G
chi={0:0,1:1,4:1,2:-1,3:-1}
S=sp.zeros(6,6)
for i in range(6):
    for j in range(6):
        if i==j: continue
        if INF in (i,j): S[i,j]=1
        else: S[i,j]=chi[(i-j)%5]
def sigma(T):
    i,j,k=T; return S[i,j]*S[j,k]*S[k,i]
TRIPLES=list(itertools.combinations(range(6),3))
x=sp.symbols('x0:6'); y=sp.symbols('y0:5')
sub={x[i]:y[i] for i in range(5)}; sub[x[5]]=-sum(y)
def restrict(F): return sp.Poly(sp.expand(F.subs(sub)),*y)
c6=sum(sigma(T)*x[T[0]]*x[T[1]]*x[T[2]] for T in TRIPLES)
s6=sum(xi**3 for xi in x)
