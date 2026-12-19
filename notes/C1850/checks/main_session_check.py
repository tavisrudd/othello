# Independent check of two claims in connections.org.
import sympy as sp, numpy as np
x=sp.symbols('x12 x13 x14 x23 x24 x34');a,b,c,d,e,f=x
X=sp.Matrix([[0,a,b,c],[a,0,d,e],[b,d,0,f],[c,e,f,0]]);S=X*X
v=lambda M:dict(zip(x,(M[0,1],M[0,2],M[0,3],M[1,2],M[1,3],M[2,3])));w=v(S)
for s in (1,-1):
    A,B,C=a+s*f,b+s*e,(c+d if s==1 else d-c)
    dot=lambda L:sp.expand(sum(sp.diff(L,k)*w[k] for k in x))
    print('n=4 triad sign',s,[sp.expand(dot(P)-Q*R)==0 for P,Q,R in ((A,B,C),(B,A,C),(C,A,B))])
rng=np.random.default_rng(1)
def run(phi,n,m):
    bal=0
    for _ in range(m):
        Z=rng.normal(size=(n,n));Z=Z+Z.T;np.fill_diagonal(Z,0);Z/=np.linalg.norm(Z)
        for _ in range(6000):
            l,U=np.linalg.eigh(Z);F=(U*phi(l))@U.T;np.fill_diagonal(F,0);F-=(F*Z).sum()*Z;Z=Z+.1*F;Z/=np.linalg.norm(Z)
        T=Z@Z*Z;off=~np.eye(n,dtype=bool);bal+=(T[off]>0).all() and np.ptp(np.abs(Z[off]))<1e-3
    return bal,m
for name,phi in (('t^2',lambda t:t*t),('exp(3t)',lambda t:np.exp(3*t)),('t^4',lambda t:t**4*8),('t^3 (not convex)',lambda t:2*t**3)): print(name,[run(phi,n,25) for n in (4,6)])
