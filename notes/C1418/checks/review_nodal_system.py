import itertools, sympy as sp
INF=5
chi={0:0,1:1,4:1,2:-1,3:-1}
S=[[0]*6 for _ in range(6)]
for i in range(6):
    for j in range(6):
        if i!=j: S[i][j]=1 if INF in (i,j) else chi[(i-j)%5]
TR=list(itertools.combinations(range(6),3))
sig=tuple(S[a][b]*S[b][c]*S[c][a] for a,b,c in TR)
y=sp.symbols('y0:5'); xs=list(y)+[-sum(y)]
mons=list(itertools.combinations_with_replacement(range(5),3))
co=sp.symbols('a0:35'); F=sum(co[k]*sp.Mul(*[y[i] for i in m]) for k,m in enumerate(mons))
eqs=[]
for w in range(6):
    p=[1-6*(i==w) for i in range(6)]
    for i in range(5): eqs.append(sp.diff(F,y[i]).subs(dict(zip(y,p[:5]))))
M=sp.Matrix([[e.coeff(c) for c in co] for e in eqs])
print("cubics on A singular at six frame points: dim =",35-M.rank())
# orbit of two-graph under S6
orb=set()
for g in itertools.permutations(range(6)):
    t=tuple(sig[TR.index(tuple(sorted(g[i] for i in T)))] for T in TR)
    orb.add(max(t,tuple(-v for v in t)))
orb=sorted(orb); print("conference two-graphs up to sign:",len(orb))
def vec(t):
    P=sp.Poly(sp.expand(sum(t[k]*xs[T[0]]*xs[T[1]]*xs[T[2]] for k,T in enumerate(TR))),*y)
    return [P.coeff_monomial(sp.Mul(*[y[i] for i in m])) for m in mons]
C=sp.Matrix([vec(t) for t in orb])
print("rank of six conference cubics:",C.rank(),"; all in nodal system:",(M*C.T).is_zero_matrix)
print("relations:",C.T.nullspace())
