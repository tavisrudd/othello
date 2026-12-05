"""Exact Hessian of one pair of cusps in the marked cubic pencil."""
import itertools
import runpy
from pathlib import Path
from sympy import Matrix, Symbol, expand, rem, factor

v=runpy.run_path(str(Path(__file__).with_name('check-limits.py')))
t=v['t']; minimal=v['minimal']; points=v['points']; pos=v['positions']; mobius=v['mobius']
def red(x): return rem(expand(x), minimal, t)
triples=set()
for aa,bb,cc,dd in itertools.product(range(5),repeat=4):
    if (aa*dd-bb*cc)%5==1:
        triples.add(tuple(sorted(pos.index(mobius((aa,bb,cc,dd),q)) for q in (5,0,1))))
assert len(triples)==10
p=Matrix(points).T
assert red((p.T*p).det())!=0
h=Matrix(6,6,lambda i,j:6*points[0][i] if i==j else t*sum(points[0][k] for tri in triples if i in tri and j in tri for k in tri if k!=i and k!=j))
q=(p.T*h*p).applyfunc(red)
# Hessian of cusp 0: radial row zero, Hessian has rank three on the four-dimensional tangent.
assert all(red(q[0,j])==0 for j in range(5))
tangent=q.extract([1,2,3,4],[1,2,3,4]);assert red(tangent.det())==0
assert any(red(tangent.extract(ii,jj).det())!=0 for ii in itertools.combinations(range(4),3) for jj in itertools.combinations(range(4),3))
# Second cusp is an isotropic direction; its polar is nonzero.
assert q[1,1]==0
c=[red(q[1,i]) for i in (2,3,4)]
assert any(c)
# Restrict remaining quadratic form to its polar hyperplane. The kernel is the cusp null direction modulo the secant.
k=next(i for i,x in enumerate(c) if x!=0)
basis=[]
for j in range(3):
    if j==k: continue
    x=[0,0,0];x[j]=c[k];x[k]=-c[j];basis.append(Matrix(x))
Q=q.extract([2,3,4],[2,3,4]);R=Matrix(2,2,lambda i,j:red((basis[i].T*Q*basis[j])[0])); assert red(R.det())==0 and any(x!=0 for x in R)
print('cusp pair polar:',c)
print('quadratic on polar hyperplane:',list(R))
print('rank 3 cusp Hessian; rank 1 residual quadratic: verified')
# Cubic term along the unique polar-null direction, with coordinate 1 set to zero.
normal=(basis[0]*(-R[0,1])+basis[1]*R[0,0]).applyfunc(red)
assert any(normal)
vector=(p.extract(range(6),[2,3,4])*normal).applyfunc(red)
cubic=red(sum(x**3 for x in vector)+t*sum(vector[i]*vector[j]*vector[k] for i,j,k in triples))
assert cubic != 0
print('cubic on polar null direction:',cubic)
g=red(sum(points[0][i]*points[0][j]*points[0][k] for i,j,k in triples))
assert g!=0
print('actual pencil smoothing at cusp:',g)
from sympy import cancel, fraction, invert

def rf(value):
    numerator, denominator = fraction(cancel(value))
    return red(red(numerator)*invert(red(denominator),minimal,t))
h1=Matrix(6,6,lambda i,j:6*points[1][i] if i==j else t*sum(points[1][k] for tri in triples if i in tri and j in tri for k in tri if k!=i and k!=j))
q1=(p.T*h1*p).applyfunc(red)
Q1=q1.extract([2,3,4],[2,3,4])
qn=(Q*normal).applyfunc(red)
alpha=rf(qn[k]/c[k])
assert all(red(qn[j]-alpha*c[j])==0 for j in range(3))
correction=rf(alpha*(normal.T*Q1*normal)[0]/2)
effective=red(cubic-correction)
assert effective!=0
print('corrected cubic after mixed line equations:',effective)
R1=Matrix(2,2,lambda i,j:red((basis[i].T*Q1*basis[j])[0]))
assert red(R1.det())==0 and any(x!=0 for x in R1)
normal1=(basis[0]*(-R1[0,1])+basis[1]*R1[0,0]).applyfunc(red)
assert any(normal1)
vector1=(p.extract(range(6),[2,3,4])*normal1).applyfunc(red)
cubic1=red(sum(x**3 for x in vector1)+t*sum(vector1[i]*vector1[j]*vector1[k] for i,j,k in triples))
qn1=(Q1*normal1).applyfunc(red)
alpha1=rf(qn1[k]/c[k])
assert all(red(qn1[j]-alpha1*c[j])==0 for j in range(3))
effective1=red(cubic1-rf(alpha1*(normal1.T*Q*normal1)[0]/2))
assert effective1!=0 and red(effective1-4*cubic1)==0
assert red(effective-4*cubic)==0
assert red((normal.T*Q*normal1)[0])==0
assert red((normal1.T*Q1*normal)[0])==0
print('both corrected cubics are four times their nonzero direct cubics; mixed terms vanish')
g1=red(sum(points[1][i]*points[1][j]*points[1][k] for i,j,k in triples))
assert g1!=0
print('second actual pencil smoothing at cusp:',g1)
