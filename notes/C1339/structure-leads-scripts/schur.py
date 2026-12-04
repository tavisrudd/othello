import sympy as sp, itertools
from sympy.combinatorics.partitions import IntegerPartition
w=sp.exp(2*sp.pi*sp.I/3); z=sp.exp(2*sp.pi*sp.I/5)
classes=[(1,[1]*5),(15,[1,1,1,-1,-1]),(20,[1,w,w**2,w,w**2]),(12,[1,z,z**2,z**3,z**4]),(12,[1,z**2,z**4,z,z**3])]
def schur(lam,xs):
    n=len(xs); lam=list(lam)+[0]*(n-len(lam))
    xs=[sp.Symbol('x%d'%i) for i in range(n)]
    num=sp.Matrix(n,n,lambda i,j: xs[j]**(lam[i]+n-1-i)); den=sp.Matrix(n,n,lambda i,j: xs[j]**(n-1-i))
    return sp.cancel(num.det()/den.det()), xs
for lam in [(1,1,1,1,1),(2,2,1),(2,1,1,1),(2,2,2),(3,3)]:
    s,xs=schur(lam,[0]*5)
    tot=0
    for c,e in classes:
        tot+=c*s.subs(dict(zip(xs,e)))
    print(lam, sp.nsimplify(sp.N(tot/60,30)))
