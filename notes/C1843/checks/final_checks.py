from mpmath import *
import numpy as np, itertools
from fractions import Fraction as Fr
from scipy.stats import norm
mp.dps=170
x,f=[mpf(t) for t in open('x6.txt').read().split()]
d=f/sqrt(6)
print('n6 relation residual',nstr(-960*x*f+67*f*f+135,5),' E|G|',nstr(sqrt(6)*x,20),'=67d/160+9/(64d):',nstr(67*d/160+9/(64*d),20))
a=Fr(-36601200177520913,3710851743744000);b=Fr(1009467841466686063,9895604649984000)
A=a+b/6*Fr(67,160);B=b/6*Fr(9,64)
print('n6 beta2 d2 = A d + B/d:',A,B,nstr(mpf(A.numerator)/A.denominator*d+mpf(B.numerator)/B.denominator/d,20))
# exact-type decision: ||K - tr/10||^2 along s+tc is a quartic in t
g=(1+5**.5)/2
V=np.array([(0,1,g),(0,1,-g),(1,g,0),(1,-g,0),(g,0,1),(-g,0,1)])/np.sqrt(1+g*g)
S=np.rint(5**.5*(V@V.T-np.eye(6)));Q=np.linalg.svd(np.eye(6)-1/6)[0][:,:5]
s=np.einsum('ia,ib,ic->abc',Q,Q,Q);c=np.zeros((6,)*3)
for i,j,k in itertools.permutations(range(6),3): c[i,j,k]=S[i,j]*S[j,k]*S[i,k]/6
c=np.einsum('ijk,ia,jb,kc->abc',c,Q,Q,Q);pr=list(itertools.combinations(range(5),2))
def dev(t):
    C=s+t*c;K=np.array([[(C[a]@C[b]-C[b]@C[a])[p,q] for p,q in pr] for a,b in pr]);K-=np.trace(K)/10*np.eye(10);return (K**2).sum()
ts=np.array([-2,-1,0,1,2.]);co=np.polyfit(ts,[dev(t) for t in ts],4);print('deviation quartic (t^4..1)',np.round(co,8),'roots of t^-2 part',np.roots(co[:3]))
# Fisher length law for the circumcentre: one-parameter family on {0,1,3}, theta in [-1,1]
T=np.array([0,1,3]);th=np.linspace(-1,1,20001)
W=np.exp(np.outer(th,T));W/=W.sum(1)[:,None];var=(W@T**2)-(W@T)**2
arc=np.r_[0,np.cumsum((np.sqrt(var[1:])+np.sqrt(var[:-1]))/2*np.diff(th))];L=arc[-1]
base={}
for m in (100,1000,10000):
    q=np.zeros(3*m+1);q[T]=1/3
    q1=np.zeros(4);q1[T]=1
    N=3*m+1;F=np.fft.rfft(np.r_[q1,np.zeros(N-4)],2*N)
    def pm(t):
        w=np.zeros(4);w[T]=np.exp(t*T);w/=w.sum();r=np.fft.irfft(np.fft.rfft(w,2*N)**m,2*N)[:N];return np.maximum(r,0)
    best=9
    for k in range(2,int(L*m**.5)+3):
        z=L*m**.5/(2*(k-1))
        if z>6 or z<.8: continue
        t=np.interp(np.linspace(0,L,k),arc,th);Ps=[pm(u) for u in t]
        ov=sum(np.minimum(p,r).sum() for p,r in zip(Ps,Ps[1:]));best=min(best,(1+ov)/k)
    zz=np.linspace(.5,6,20001);K=L*m**.5/(2*zz)
    print('m',m,'overlap (equal Fisher spacing)',round(best,6),'Gaussian formula',round(((1+K*2*norm.sf(zz))/(K+1)).min(),6),'leading',round(2*np.log(m)**.5/(L*m**.5),6))
