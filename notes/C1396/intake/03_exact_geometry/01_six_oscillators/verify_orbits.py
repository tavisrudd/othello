import itertools as it
import sympy as s
from collections import Counter
C=s.Matrix([[0,1,1,1,1,1],[1,0,1,-1,-1,1],[1,1,0,1,-1,-1],[1,-1,1,0,1,-1],[1,-1,-1,1,0,1],[1,1,-1,-1,1,0]])
x=s.symbols('x', real=True); lam=s.symbols('lambda')
print('C^2=',C*C)
G=[]; H=[]
for p in it.permutations(range(6)):
 for sign in [1,-1]:
  d=(1,)+tuple(sign*int(C[p[0],p[j]]) for j in range(1,6))
  if all(d[i]*d[j]*C[p[i],p[j]]==sign*C[i,j] for i in range(6) for j in range(i+1,6)):
   (G if sign==1 else H).append((p,d))
print('group',len(G),len(H))
# binary
binary=Counter(); polys={}; reps={}
for v in it.product([1,-1], repeat=5):
 z=s.Matrix([1,*v]); W=s.diag(*z)*C*s.diag(*z); L=s.diag(*(W*s.ones(6,1)))-W; E=-sum(W)/2
 binary[E]+=1; polys.setdefault(E,set()).add(str(s.factor(L.charpoly(lam).as_expr()))); reps[E]=list(z)
print('binary',binary,polys,reps)
expected={-5:lam*(lam-6)*(lam**2-2*lam-4)**2,-3:lam*(lam-2)*(lam**2-2*lam-12)**2,3:lam*(lam+2)*(lam**2+2*lam-12)**2,5:lam*(lam+6)*(lam**2+2*lam-4)**2}
for E, vals in polys.items():
 assert vals=={str(s.factor(expected[E]))}
# use polynomials in x and I; reduce real and imaginary parts mod minimal polynomial
p=s.expand((x*x-1)*(x+1)**2+x*x); print('quartic',p)
def orbit(z,mod):
 def canon(v):
  vv=[s.expand(u*s.conjugate(v[0])) for u in v]
  return tuple((s.rem(s.re(u).expand(),mod,x),s.rem(s.im(u).expand(),mod,x)) for u in vv)
 A={canon([d[i]*z[p[i]] for i in range(6)]) for p,d in G}
 B={canon([d[i]*s.conjugate(z[p[i]]) for i in range(6)]) for p,d in G}
 return len(A),len(B),len(A|B)
z=[1,(1-s.I*x)/2,(1-s.I*x)/2,1,(1+s.I*x)/2,(1+s.I*x)/2]
print('stable orbit',orbit(z,x*x-3))
b=s.invert(x+1,p,x)*x; b=s.rem(b,p,x); print('b',b)
z=[1,s.I,-1,-s.I,x-s.I*b,x+s.I*b]
print('saddle orbit',orbit(z,p))
assert C*C==5*s.eye(6)
assert len(G)==len(H)==60
assert binary==Counter({-5:6,-3:10,3:10,5:6})
z=[1,(1-s.I*x)/2,(1-s.I*x)/2,1,(1+s.I*x)/2,(1+s.I*x)/2]
assert orbit(z,x*x-3)==(20,20,20)
z2=[1,s.I,-1,-s.I,x-s.I*b,x+s.I*b]
assert orbit(z2,p)==(30,30,30)
# Exact derivatives on the stable orbit (x = sqrt(3)).
B=s.zeros(6)
for i in (2,5):
 for j in (3,4):B[i,j]=C[i,j]
D=s.I*(B-B.T)
phase_orbit=set()
for perm,sign in G:
 w=[sign[i]*z[perm[i]] for i in range(6)]
 v=tuple(s.rem(s.expand(y*s.conjugate(w[0])),x*x-3,x) for y in w)
 phase_orbit.add(v)
slopes=Counter()
for w in phase_orbit:
 a=s.Matrix(w); slopes[s.rem(s.expand((a.conjugate().T*D*a)[0]),x*x-3,x)]+=1
assert slopes==Counter({x:4,0:12,-x:4})
print('exact slopes:',slopes)
q=s.symbols('q', nonzero=True)
Ct=C-B-B.T+q*B+B.T/q
assert (Ct*Ct-5*s.eye(6)).applyfunc(s.simplify)==s.zeros(6)
K=s.diag(3,1,3,1,3,1)-C
assert s.factor(K.charpoly(lam).as_expr())==lam**2*(lam-4)**2*(lam**2-4*lam-6)
print('normal Hessian polynomial:',s.factor(K.charpoly(lam).as_expr()))
print('All exact assertions passed.')
