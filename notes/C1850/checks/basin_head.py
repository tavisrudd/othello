# Balance flow: share of a basin inside the largest round cap about its attractor, and typical angle.
# Bound: a point with one node isolated is fixed by a switching, so lies in no basin. Distance: sin phi = sqrt(2/n).
import numpy as np, itertools
from scipy.special import betainc
rng=np.random.default_rng(4)
for n in (4,5,6,8,10,20):
    N=n*(n-1)//2; cap=.5*betainc((N-1)/2,.5,2/n); print('n',n,'dim',N-1,'cap/basin <=',f'{cap*2.0**(n-1):.2e}')
def run(n,m):
    X=rng.normal(size=(m,n,n));X=(X+X.transpose(0,2,1))/2;i=np.arange(n);X[:,i,i]=0
    Z=X/np.linalg.norm(X,axis=(1,2))[:,None,None];Z0=Z.copy()
    for _ in range(6000):
        F=Z@Z;F[:,i,i]=0;Z=Z+.15*F;Z/=np.linalg.norm(Z,axis=(1,2))[:,None,None]
    ok=np.abs(np.abs(Z).sum((1,2))/np.sqrt(n*(n-1))-1)<1e-6
    c=(Z0*Z).sum((1,2))[ok];return ok.mean(),np.degrees(np.arccos(c)).mean(),np.degrees(np.arccos(c)).min(),np.degrees(np.arcsin(np.sqrt(2/n)))
for n,m in ((5,4000),(10,3000),(20,1500),(40,300),(80,60)):
    a=run(n,m);print('n',n,'balanced',round(a[0],3),'mean start angle',round(a[1],1),'min',round(a[2],1),'cap radius',round(a[3],1))
