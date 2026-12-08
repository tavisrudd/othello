from itertools import product, combinations, permutations
from collections import Counter
from functools import lru_cache
from math import comb
import sympy as sp
import networkx as nx

# Independent finite-field enumeration from explicit representatives, rather than symbolic orbit reductions.
# Find a good split prime with all energies distinct, and use direct field equations.
P = next(p for p in sp.primerange(59, 100000) if p%12==1 and sum((a**4+2*a**3+a*a-2*a-1)%p==0 for a in range(p))==4)
i = next(x for x in range(P) if (x*x+1)%P==0)
zeta=next(x for x in range(P) if (x*x-x+1)%P==0)
C=[[0 if j==k else 1 if 0 in (j,k) or (j-k)%5 in (1,4) else -1 for k in range(6)] for j in range(6)]
assert sp.Matrix(C)**2==5*sp.eye(6)

def normalize(v): return tuple(x*pow(v[0],-1,P)%P for x in v)
def group(sign):
    for perm in permutations(range(6)):
        d=[1]+[sign*C[perm[0]][perm[j]] for j in range(1,6)]
        if all(d[j]*d[k]*C[perm[j]][perm[k]]==sign*C[j][k] for j,k in combinations(range(6),2)):
            yield perm,d
G=list(group(1)); A=list(group(-1)); assert len(G)==len(A)==60

def orbit(v,g): return {normalize([d[j]*v[p[j]]%P for j in range(6)]) for p,d in g}
def check(v):
    w=[pow(x,-1,P) for x in v]
    assert all((v[j]*sum(C[j][k]*w[k] for k in range(6))-w[j]*sum(C[j][k]*v[k] for k in range(6)))%P==0 for j in range(6))
    weights=[[C[j][k]*(v[j]*w[k]+w[j]*v[k])%P for k in range(6)] for j in range(6)]
    L=sp.Matrix(5,5,lambda a,b: sum(weights[a+1]) if a==b else -weights[a+1][b+1]); assert L.det()%P!=0
binary={tuple([1,*v]) for v in product((1,P-1),repeat=5)}
tri=[orbit((1,pow(zeta,-1,P),pow(zeta,-1,P),1,zeta,zeta),g) for g in (G,A)]
quart=[]
for a in range(P):
    if (a**4+2*a**3+a*a-2*a-1)%P==0:
        b=(a**3+a*a-1)%P
        quart.append(orbit((1,i,P-1,-i%P,(a-i*b)%P,(a+i*b)%P),G))
assert [len(s) for s in tri+quart]==[20,20,30,30,30,30]
all_pts=set.union(binary,*tri,*quart); assert len(all_pts)==192
for v in all_pts: check(v)
print('Split prime',P,'192 distinct stationary reductions; all reduced log Jacobians nonzero')

def phase_norm(v): return tuple((x-v[0])%12 for x in v)
edges=set()
for p,d in G:
    endpoints=[phase_norm([v[p[j]]+(6 if d[j]<0 else 0) for j in range(6)]) for v in [(1,3,5,-3,-1,1),(-1,3,7,-3,-1,1)]]
    edges.add(tuple(sorted(endpoints)))
H=nx.Graph(); H.add_edges_from(edges)
assert nx.is_isomorphic(H,nx.dodecahedral_graph()); print('Independent graph isomorphism:',H.number_of_nodes(),H.number_of_edges())

# Use a different prime and elimination without normalized pivot rows.
# Hadamard bound < 56 for all square disjoint minors, so characteristic 59 is safe.
C10=[[0 if a==b else 1 if 0 in (a,b) or (a-1)//3==(b-1)//3 or (a-1)%3==(b-1)%3 else -1 for b in range(10)] for a in range(10)]
assert sp.Matrix(C10)**2==9*sp.eye(10)
@lru_cache(None)
def rank(S,T):
    if not S or not T: return 0
    B=[[C10[a][b]%59 for b in T] for a in S]; r=0
    for j in range(len(T)):
        k=next((k for k in range(r,len(S)) if B[k][j]),None)
        if k is None: continue
        B[r],B[k]=B[k],B[r]; p=B[r][j]
        for k in range(r+1,len(S)):
            q=B[k][j]
            B[k]=[(p*x-q*y)%59 for x,y in zip(B[k],B[r])]
        r+=1
        if r==len(S): break
    return r
D={}
for colors in product(range(3),repeat=10):
    S=tuple(j for j,x in enumerate(colors) if x==1); T=tuple(j for j,x in enumerate(colors) if x==2)
    if min(len(S),len(T))<2: continue
    r=rank(S,T)
    if r<min(len(S),len(T)) and all(rank(S[:j]+S[j+1:],T)==r for j in range(len(S))) and all(rank(S,T[:j]+T[j+1:])==r for j in range(len(T))): D[S,T]=r
profile=Counter((len(s),len(t),r) for (s,t),r in D.items()); print('Independent rank census',len(D),sorted(profile.items())); assert len(D)==1590
surfaces=[(s,t,r) for (s,t),r in D.items() if len(s)+len(t)-2*r-2==2]; assert len(surfaces)==330
for (s,t),r in D.items():
    if (s,t,r) in surfaces: continue
    assert any(set(s)<=set(S) and set(t)<=set(T) and rank(S,t)==r and rank(s,T)==r for S,T,a in surfaces)
print('All smaller strata contained in one of 330 dimension-two closures')

def K(s,t,q):
    return sum((-1)**(len(s)-k)*q**(k-rank(a,t)) for k in range(len(s)+1) for a in combinations(s,k))//(q-1)
for q in (59,61,67):
    count=sum(K(s,t,q)*K(t,s,q) for s,t in D)
    assert count==330*q*q-120*q-210
    print('Independent boundary count',q,count)
assert (48620-1860)**3//(48620**2)==43250
print('All independent assertions passed')
