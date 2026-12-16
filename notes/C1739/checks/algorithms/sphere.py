# exact even moments of T on weighted sphere via Gaussian series: G=prod A, c_j via I_j ; independent: recursion from formula; check by MC, then width test mod p
from fractions import Fraction as F
from math import factorial as f
import numpy as np, itertools
from collections import Counter
src=open('phasor.py').read(); ns={}
exec(src[src.index("p=2**31-1"):src.index("def width")],globals())
def dfact(k):
    r=1
    while k>1: r*=k;k-=2
    return r
# direct: E (sum w_i Y_i^3)^{2l}, Y_i~N(0,1/w_i): odd w_i powers; Y=B+R X => sum = B^3+3BR^2+R^3 T
def polyE(n,M,w):
    # g[k]=E (sum w_i Y_i^3)^{2k}: product of egf
    P=[F(1)]+[F(0)]*M
    for wi in w:
        a=[F(dfact(6*j-1))*F(1,1)/(F(wi)**j)/f(2*j) for j in range(M+1)]
        P=[sum(P[i]*a[j-i] for i in range(j+1)) for j in range(M+1)]
    g=[P[k]*f(2*k) for k in range(M+1)]
    ER=lambda e:_er(n,e)
    m=[F(1)]
    for k in range(1,M+1):
        # E (B^3+3BR^2 + R^3T)^{2k} = sum_j C(2k,2j) m_j E[R^{6j}(B^3+3BR^2)^{2k-2j}]
        tot=F(0)
        for j in range(k+1):
            e=2*k-2*j; s=F(0)
            for i in range(e+1): # (B^3)^{e-i}(3BR^2)^i
                s+=f(e)//(f(i)*f(e-i))*3**i*dfact(3*(e-i)+i-1)*ER(6*j+2*i)
            c=f(2*k)//(f(2*j)*f(e))*s
            if j<k: tot+=c*m[j]
            else: lead=c
        m.append((g[k]-tot)/lead)
    return m
from functools import lru_cache
@lru_cache(None)
def _er(n,e): # E R^e, R^2 chi2 n-1, e even
    r=F(1)
    for i in range(e//2): r*=(n-1+2*i)
    return r
rng=np.random.default_rng(1)
w=np.array([3,1,1,1,10])/16; Y=rng.normal(size=(2000000,5))/np.sqrt(w); Y-=(Y@w)[:,None]; Y/=np.sqrt((Y**2@w))[:,None]; T=(Y**3)@w
m=polyE(5,4,[F(3,16),F(1,16),F(1,16),F(1,16),F(10,16)]); print('MC',[(T**(2*l)).mean() for l in (1,2,3)],[float(x) for x in m[1:4]])
for ww in [(1,1,1),(1,1,2),(1,2,3),(1,2,4),(1,1,1,1),(1,1,1,1,1),(1,1,1,3)]:
    c=Counter(ww);D=1
    for v in c.values(): D*=v+1
    q0=sum(sum((n-2*k)*a for (a,n),k in zip(c.items(),ks))==0 for ks in itertools.product(*[range(n+1) for n in c.values()]))
    r=(D-q0)//2-1; s=sum(ww); dm=14 if r<=2 else 11; need=(r+1)*(dm+1)+12+r+3
    m=polyE(len(ww),need,[F(x,s) for x in ww]); M=[x.numerator*pow(x.denominator,-1,p)%p for x in m]
    print(ww,'claimed',r,'r-1 exists',exists(M,r-1,dm) if r>1 else '-', 'r min degree',next((d for d in range(dm+1) if exists(M,r,d)),None),'q0',q0)
