import numpy as np, itertools
from scipy.optimize import minimize
rng=np.random.default_rng(2)
worst={a:0 for a in (.25,.5,.75)}
for _ in range(6000):
    n=rng.integers(2,7);m=rng.integers(1,n); S=list(itertools.combinations(range(n),m)); M=np.zeros((len(S),n))
    for i,s in enumerate(S): M[i,list(s)]=1
    sc=rng.choice([1,4,10])
    lt=rng.normal(size=n)*sc; lq=rng.normal(size=n)*sc
    g=lambda l:(lambda z:z-z.max()-np.log(np.exp(z-z.max()).sum()))(M@l)
    P=g(lt);Q=g(lq);b=np.exp(P)@M;x=np.exp(Q)@M
    if min(b.min(),x.min(),(1-b).min(),(1-x).min())<1e-12: continue
    K=(np.exp(P)*(P-Q)).sum()
    if K<1e-6: continue
    lg=lambda u:np.log(u)-np.log1p(-u)
    for a in worst:
        Q2=g(lq+a*(lg(b)-lg(x))); worst[a]=max(worst[a],(np.exp(P)*(P-Q2)).sum()/K)
print('worst K_next/K',worst,'claimed .75,.5,unbounded')
# C1525: U_k via convex min, compare to CG min-max by brute LP for k=1,2
def S(y):
    y=np.r_[0,y]; return sum(1/np.prod([abs(1-np.exp(y[i]-y[j])) for j in range(len(y)) if j!=i]) for i in range(len(y)))
from scipy.optimize import linprog
def minimax(lam,k):
    A=[];b=[]
    for l in lam:
        r=[l**j for j in range(1,k+1)]; A.append(r+[-1]);b.append(-1);A.append([-z for z in r]+[-1]);b.append(1)
    return linprog([0]*k+[1],A_ub=A,b_ub=b,bounds=[(None,None)]*k+[(0,None)]).fun
for k in (1,2,3):
    f=lambda z:(lambda t: S(np.sort(np.log1p(np.exp(z)/np.exp(z).sum()))))(0)
    U=max(1/minimize(f,rng.normal(size=k),method='Nelder-Mead',options=dict(xatol=1e-10,fatol=1e-12,maxiter=20000)).fun for _ in range(6))
    br=0
    for _ in range(4000):
        t=rng.dirichlet(np.ones(k)*.6) if rng.random()<.6 else rng.dirichlet(np.ones(k+2)*.5); br=max(br,minimax(np.r_[1,1+t],k))
    print('k',k,'U_k',U,'random search sup',br)
