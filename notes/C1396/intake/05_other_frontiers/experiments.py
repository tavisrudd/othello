from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb, log, pi
import numpy as np


def paley(p):
    squares = {i*i % p for i in range(1,p)}
    C = np.ones((p+1,p+1), dtype=np.int64)
    for i in range(1,p+1):
        for j in range(1,p+1):
            C[i,j] = 0 if i==j else (1 if (i-j)%p in squares else -1)
    C[0,0]=0
    assert np.array_equal(C@C,p*np.eye(p+1,dtype=np.int64))
    return C


def cut_checks(p):
    C=paley(p); n=p+1; m=n//2
    fs={}
    for S in combinations(range(n),4):
        a,b,c,d=S
        fs[S]=int(C[a,b]*C[b,c]*C[c,d]*C[d,a]+C[a,b]*C[b,d]*C[d,c]*C[c,a]+C[a,c]*C[c,b]*C[b,d]*C[d,a])
    mu=F(sum(fs.values()),len(fs))
    assert mu==F(-3,n-3)
    hist=Counter()
    for Y in combinations(range(n),m):
        A=C[np.ix_(Y,Y)]; A2=A@A
        tr4=int(np.trace(A2@A2))
        assert tr4==m*(m-1)*(2*m-3)+8*sum(fs[S] for S in combinations(Y,4))
        hist[m*p*p-2*p*m*(m-1)+tr4]+=1
    mean=sum(F(v,p*p)*k for v,k in hist.items())/comb(n,m)
    moments=[sum((F(v,p*p)-mean)**j*k for v,k in hist.items())/comb(n,m) for j in (2,3,4)]
    if m>=4:
        lower=F(64,p**4)*F(comb(n-8,m-4),comb(n,m))*sum((v-mu)**2 for v in fs.values())
        assert moments[0]==lower
        print('n=',n,'exact variance formula=',lower)
    print('four-set histogram:',dict(Counter(fs.values())), 'purity mean:',mean, 'central moments 2,3,4:',moments)


def winding_check():
    n=12; B=np.zeros((n,n))
    for j in range(n):
        B[j,j]=-1; B[(j+1)%n,j]=1
    L=B@B.T; P=B.T@np.linalg.pinv(L)@B
    k=np.zeros(n); k[0]=-1; p=-2*pi*(np.eye(n)-P)@k
    beta=np.max(np.sum(abs(P),axis=1)); gamma=.8
    assert np.max(abs(p))+beta*(gamma-np.sin(gamma))<=gamma
    assert beta*(1-np.cos(gamma))<1
    delta=p.copy()
    for _ in range(30): delta=p+P@(delta-np.sin(delta))
    assert np.linalg.norm(B@np.sin(delta))<1e-12
    print('12-cycle certificate: beta=',beta,'gamma=',gamma,'edge phase=',delta[0], 'minimum nonzero Hessian eigenvalue=',np.linalg.eigvalsh(B@np.diag(np.cos(delta))@B.T)[1])


def kick_check(rng):
    n=8; C=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); np.fill_diagonal(C,0)
    theta=rng.uniform(-pi,pi,n); omega=rng.normal(size=n)
    f=lambda t: omega+np.imag(np.exp(-1j*t)*(C@np.exp(1j*t)))
    base=f(theta); recovered=np.zeros_like(C)
    for j in range(n):
        e=np.zeros(n); e[j]=pi/2; plus=f(theta+e); minus=f(theta-e)
        recovered[:,j]=((plus-minus)/2+1j*(2*base-plus-minus)/2)*np.exp(-1j*(theta[j]-theta))
    np.fill_diagonal(recovered,0)
    assert np.max(abs(recovered-C))<1e-12
    print('phase-kick maximum reconstruction error:',np.max(abs(recovered-C)))


def gumbel_experiment(rng,n,trials=96,rho=.8,dt=.05):
    theta=rng.uniform(-pi,pi,(trials,n)); hits=np.full(trials,np.nan)
    def rhs(t):
        z=np.exp(1j*t); return np.imag(z.mean(axis=1)[:,None]*np.conj(z))
    t=0.; r=abs(np.exp(1j*theta).mean(axis=1))
    hits[r>=rho]=0.
    while np.isnan(hits).any() and t<35:
        k1=rhs(theta); theta+=dt*rhs(theta+dt*k1/2)
        r_next=abs(np.exp(1j*theta).mean(axis=1))
        cross=np.isnan(hits)&(r_next>=rho)
        hits[cross]=t+dt*(rho-r[cross])/(r_next[cross]-r[cross])
        t+=dt; r=r_next
    vals=hits-log(n)-log(rho*rho/(1-rho*rho))
    print('n=',n,'trials=',trials,'centered hitting-time mean=',np.nanmean(vals),'median=',np.nanmedian(vals),'std=',np.nanstd(vals),'unreached=',np.isnan(hits).sum())


if __name__=='__main__':
    for p in (5,13,17): cut_checks(p)
    rng=np.random.default_rng(20261207)
    winding_check(); kick_check(rng)
    print('Numerical Gumbel comparison: limiting mean 0.5772, median 0.3665, std 1.2825')
    for n in (64,256,1024): gumbel_experiment(rng,n)
