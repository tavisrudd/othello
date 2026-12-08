import itertools as it
from collections import Counter,defaultdict
import sympy as sp
from boundary10 import C, ALL, rank, full, inds, subs
C=sp.Matrix(C)
def kernel_sample(M):
    B=M.nullspace();
    for k in range(7,30):
        x=sum((k**i*b for i,b in enumerate(B)),sp.zeros(M.cols,1))
        if all(x):return x
    raise ValueError(M)

def get_tangent(s,t):
    S,T,U=inds(s),inds(t),inds(ALL^s^t); p,q,m=len(S),len(T),len(U); R=C.extract(T,S)
    z=sp.zeros(10,1);w=sp.zeros(10,1)
    for i,a in zip(S,kernel_sample(R)):z[i]=a
    for i,a in zip(T,kernel_sample(R.T)):w[i]=a
    # tangent chart for m>0: t has no linear component; w_S=z_T=0 to first order
    iz=S[1:]+U; iw=T[1:]+U
    L=sp.zeros(10,len(iz)+len(iw))
    for j,k in enumerate(iz):
        L[:,j]=sp.eye(10)[:,k]*(C*w)[k]-sp.diag(*w)*C[:,k]
    for j,k in enumerate(iw,len(iz)):
        L[:,j]=sp.diag(*z)*C[:,k]-sp.eye(10)[:,k]*(C*z)[k]
    N=L.nullspace(); vecs=[sp.Matrix([v[iz.index(k)] for k in U]+[v[len(iz)+iw.index(k)] for k in U]) for v in N]
    K=sp.Matrix.hstack(*vecs).columnspace() if vecs else []
    return z,w,U,K
if __name__=='__main__':
    ct=Counter();ex={}
    for s in range(1,ALL):
        for t in subs(ALL^s):
            p,q=s.bit_count(),t.bit_count()
            if (p,q) not in ((2,4),(4,4)):continue
            r=rank(s,t)
            if r!=p//2 or not full(s,t,r):continue
            z,w,U,K=get_tangent(s,t)
            m=len(U);key=(p,q,len(K),sum((C*z)[k]==0 for k in U),sum((C*w)[k]==0 for k in U));ct[key]+=1;ex[key]=(s,t,K)
    print(ct)
    for k,(s,t,K) in ex.items():print(k,inds(s),inds(t),K)
    checks=Counter()
    for s in range(1,ALL):
        for t in subs(ALL^s):
            p,q=s.bit_count(),t.bit_count()
            if (p,q) not in ((2,4),(4,4)):continue
            r=rank(s,t)
            if r!=p//2 or not full(s,t,r):continue
            z,w,U,K=get_tangent(s,t);m=len(U);d=len(K)
            xs=sp.symbols('x:'+str(d)); v=sp.Matrix.hstack(*K)*sp.Matrix(xs)
            polys=[sp.expand(v[i]*v[i+m]-v[0]*v[m]) for i in range(1,m)]
            if d==1: assert any(f!=0 for f in polys)
            elif d==2:
                assert any(f.subs({xs[0]:1,xs[1]:0})!=0 for f in polys)
                assert sp.gcd_list([f.subs(xs[1],1) for f in polys]) in (1,-1)
            else: raise ValueError(d)
            checks[p,q]+=1
    print('projectivized normal tangent cone has no common zero of leading field forms:',checks)
