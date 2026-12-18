import numpy as np
from scipy.special import gammaln
rng=np.random.default_rng(5)
# (1) small-ball bound P(|G|<=h) <= 2 d h for samples of six, d=0.689100...
d=0.689100429937;N=20_000_000
G=np.empty(0)
def sk(n,N):
    out=[]
    for _ in range(N//1000000):
        x=rng.normal(size=(1000000,n));x-=x.mean(1,keepdims=True);out.append(n**.5*(x**3).sum(1)/((x**2).sum(1))**1.5)
    return np.abs(np.concatenate(out))
g=sk(6,N)
for h in (.0242,.1,.3,.5,1,1.5): print('n=6 h',h,'P/(2dh)',round((g<=h).mean()/(2*d*h),4))
# (2) local lemma for sliding windows of six: D=10 neighbours
h=1/(2*np.e*d*11);print('LLL h for windows',h)
# (3) trinomial, d=2: Fisher volume 2*pi; Gaussian prediction (log m +1)/m
for m in (60,200,600):
    i,j=np.meshgrid(np.arange(m+1),np.arange(m+1),indexing='ij');k=m-i-j;ok=k>=0;i,j,k=i[ok],j[ok],k[ok]
    mult=gammaln(m+1)-gammaln(i+1)-gammaln(j+1)-gammaln(k+1)
    q=np.exp(mult+gammaln(i+.5)+gammaln(j+.5)+gammaln(k+.5)-3*gammaln(.5)+gammaln(1.5)-gammaln(m+1.5))
    ov=lambda p:np.minimum(q,np.exp(mult+i*np.log(p[0])+j*np.log(p[1])+k*np.log(p[2]))).sum()
    av=np.mean([ov(p) for p in rng.dirichlet([.5]*3,400)])
    print('m',m,'Jeffreys mixture: centre',round(ov((1/3,)*3),5),'Jeffreys average',round(av,5),'prediction',round((np.log(m)+1)/m,5),'vertex-ish',round(ov((.98,.01,.01)),5))
