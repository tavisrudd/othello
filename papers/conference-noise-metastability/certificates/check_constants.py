from itertools import combinations, product
import sympy as S
from collections import Counter

n=10
cells=list(product(range(3),repeat=2))
C=S.ones(n)-S.eye(n)
for i,(a,b) in enumerate(cells,1):
    for j,(c,d) in enumerate(cells,1):
        if i!=j: C[i,j]=1 if a==c or b==d else -1
assert C*C==9*S.eye(n)
rows=[S.Matrix([1]+[-1 if a==i else 1 for a,b in cells]) for i in range(3)]
cols=[S.Matrix([1]+[-1 if b==j else 1 for a,b in cells]) for j in range(3)]
V=S.Matrix.hstack(*rows,*[-v for v in cols])
assert C*V==3*V
assert V.T*V==12*S.eye(6)-2*S.ones(6)
assert V*V.T==6*S.eye(10)+2*C
for i,j in combinations(range(6),2):
    s,t=V[:,i],V[:,j]
    a=[k for k in range(10) if s[k]==t[k]]
    b=[k for k in range(10) if s[k]!=t[k]]
    assert sorted([len(a),len(b)])==[4,6]
    R=C.extract(a,b)
    ev=(R*R.T/9).eigenvals()
    assert ev[S.Rational(8,9)]==3 and set(ev)=={0,S.Rational(8,9)}
    assert 4*S.Rational(len(a)*len(b),10)==S.Rational(48,5)
# Check all row partition labels and the K5 incidence switching.
assert len({tuple(v) for v in V.tolist()} | {tuple(-x for x in v) for v in V.tolist()})==20
W=S.diag(*V[:,0])*V
M=(W[:,1:]+S.ones(10,5))/2
assert all(sum(M.row(i))==2 for i in range(10))
assert len(set(map(tuple,M.tolist())))==10
assert M.T*M==3*S.eye(5)+S.ones(5)
P=S.eye(10)-M*(M.T*M).inv()*M.T
assert P==(S.eye(10)-S.diag(*V[:,0])*C*S.diag(*V[:,0])/3)/2
u=S.symbols('u0:4'); u=S.Matrix([*u,-sum(u)])
x=M*u
Q=(13*(u.dot(u))**2-20*sum(v**4 for v in u))/8
assert S.expand(Q-S.Rational(3,4)*(P*x.applyfunc(lambda v:v**2)).dot(P*x.applyfunc(lambda v:v**2)))==0
# Transverse Hessian of quartic on one null ray; S5 gives all rays.
v=S.Matrix(S.symbols('v0:5')); q=(13*(v.dot(v))**2-20*sum(t**4 for t in v))/8
H=S.hessian(q,list(v)).subs(dict(zip(v,[4,-1,-1,-1,-1])))
B=S.Matrix([[0,0,0],[1,0,0],[0,1,0],[0,0,1],[-1,-1,-1]])
assert B.T*H*B==100*B.T*B
# exact transverse determinant and resistance integral
c=S.symbols('c',real=True)
assert S.simplify((3*(1-c))*(3*(1+c)))==9-9*c**2
tau=S.symbols('tau',real=True)
assert S.integrate(S.sin(2*tau)**3,(tau,0,S.pi/2))==S.Rational(2,3)
R=S.simplify(S.sqrt(S.Rational(48,5))*64*S.sqrt(2)/(2*S.pi)**4)
print('Arc length:',S.pi*S.sqrt(S.Rational(12,5)))
print('Resistance R:',R,'  g:',S.simplify(1/R))
print('Arc conductance numeric:',S.N(1/R,12))
print('All exact matrix, cut, quartic, and scalar integral assertions passed.')
# Order-six comparison: use the explicit generalized Petersen graph G(10,2).
A=S.zeros(20)
for i in range(10):
    for a,b in [(i,(i+1)%10),(i,i+10),(i+10,10+(i+2)%10)]:
        A[a,b]=A[b,a]=1
lam=S.symbols('lambda')
assert S.expand((3*S.eye(20)-A).charpoly(lam).as_expr()-lam*(lam-5)**4*(lam-3)**4*(lam-2)**5*(lam**2-6*lam+4)**3)==0
a=(S.sqrt(2*S.sqrt(2)-1)+S.sqrt(2)-1)/2
b=(S.sqrt(2*S.sqrt(2)-1)-S.sqrt(2)+1)/2
assert S.simplify(a*a+b*b-1)==0 and S.simplify(a-b-a*b)==0
D=(2-2*a)*(2+2*b)*12*a*b*(2*a*a-2*b*b+2*a+2*b)
kappa=(2-2*a)/(2*S.pi)*S.sqrt(9/D)
print('Dodecahedral Laplacian polynomial: verified')
print('Six-mode saddle determinant magnitude:',S.N(D,12),' edge prefactor:',S.N(kappa,12))
