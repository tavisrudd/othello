from mpmath import mp, mpf, findroot, factorial, polyroots
import numpy as np, random
from math import comb
mp.dps=40
a=[None,mpf(1)]
for j in range(2,30): a.append(sum(a[i]*a[j-i] for i in range(1,j))/j)
b=[None]+[(-1)**(j-1)*a[j]/j for j in range(1,30)]
def moments(x,s,t,M):
    from mpmath import mpf
    L=[mpf(0)]+[b[j]*sum(mpf(v)**j for v in x)+(s if j==1 else 0)+(b[j//2]*t**(j//2) if j%2==0 else 0) for j in range(1,M+1)]
    E=[mpf(1)]
    for k in range(1,M+1): E.append(sum(i*L[i]*E[k-i] for i in range(1,k+1))/k)
    return [E[k]*factorial(k)**2 for k in range(M+1)]
# MC sanity
rng=np.random.default_rng(0); x=[.3,1.1,2.];v,w=1.4,.5;N=4000000
th=rng.uniform(0,2*np.pi,(3,N)); X=sum(np.sqrt(xi)*np.cos(t) for xi,t in zip(x,th))+rng.normal(size=N)*v**.5; Y=sum(np.sqrt(xi)*np.sin(t) for xi,t in zip(x,th))+rng.normal(size=N)*w**.5
H=X*X+Y*Y; m=moments(x,v+w,((v-w)/2)**2,4); print('MC',[float((H**j).mean()) for j in (1,2,3,4)],[float(z) for z in m[1:]])
g=lambda B:(1-B**5)**3-4*(1-B**3)**5
B=findroot(g,mpf('.6753'));c=(2*(1-B**3))**(mpf(1)/3)
P=lambda x,k:sum(mpf(z)**k for z in x)
A=[0,1,1];Bb=[B,B,c];De=P(Bb,2)-2;Ga=2-P(Bb,4);d=De/4;s_=11*Ga/(12*De);tA=(s_-d)/2;tB=(s_+d)/2
mA=moments(A,8-P(A,1),tA,7);mB=moments(Bb,8-P(Bb,1),tB,7)
print('pair b,c',float(B),float(c),'t',float(tA),float(tB),'diffs',[float(u-v) for u,v in zip(mA,mB)])
for x,s,t in ((A,8-P(A,1),tA),(Bb,8-P(Bb,1),tB)): print('  spectrum ok', s>=2*t**.5, [float(s/2-t**.5)])
# 8-direction form real-rootedness for degrees used n<=7, at many lambda
bad=0
for lam in np.linspace(0,.5,41):
    lam=mpf(float(lam)); T=[]
    for j in range(5):
        h=sum((1-lam)**(j-i)*lam**i for i in range(j+1)); T.append((-1)**j*a[j+1]/(2*(j+1)*a[2*j+2])*h)
    T=[z*2 for z in T] if abs(T[0]-.5)<1e-9 else T
    cf=[comb(8,2*j)*T[j] for j in range(5)]
    r=polyroots(cf,maxsteps=200,extraprec=100)
    if not all(abs(z.imag)<1e-20 and z.real>0 for z in r): bad+=1
print('T(1)=',T[0],'forms with nonreal/nonpositive roots',bad)
# uniqueness attack n=3 at 6 moments: for x scan y with P3,P5 equal; solve t,t' from orders 2,4; test order 6
cnt=0;mn=9
cd={2*r:b[r]/(2*r*b[2*r]) for r in range(1,6)}
import itertools
from scipy.optimize import brentq
cj={k:float(v) for k,v in cd.items()}
def ys(x,y1):
    p3=sum(z**3 for z in x)-y1**3;p5=sum(z**5 for z in x)-y1**5
    if p3<=0 or p5<=0: return None
    f=lambda u: u**5+max(p3-u**3,0)**(5/3)-p5
    lo=0;hi=(p3/2)**(1/3)
    if f(lo)*f(hi)>0: return None
    u=brentq(f,lo,hi,xtol=1e-15); return (y1,u,max(p3-u**3,0)**(1/3))

def G(x,y1):
    y=ys(x,y1)
    if y is None: return None
    D=lambda k:sum(z**k for z in x)-sum(z**k for z in y)
    dt=-D(2)/2/cj[2]
    if dt==0: return None
    st=-D(4)/4/cj[4]/dt; t=(st+dt)/2;t2=(st-dt)/2
    return (D(6)/6+cj[6]*(t**3-t2**3)),t,t2,y,dt
n=0;real=0;kinds={}
for _ in range(1500):
    x=sorted(rng.random(3)); grid=np.linspace(0,1.2,121); vals=[G(x,u) for u in grid]
    for u0,u1,v0,v1 in zip(grid,grid[1:],vals,vals[1:]):
        if v0 is None or v1 is None or min(v0[1],v0[2],v1[1],v1[2])<0: continue
        if v0[0]*v1[0]<0:
            n+=1; a_,b_=u0,u1
            for _i in range(60):
                m_=(a_+b_)/2; vm=G(x,m_)
                if vm is None: break
                if vm[0]*v0[0]>0: a_=m_
                else: b_=m_
            e=G(x,a_)
            if e is None: kinds['none']=kinds.get('none',0)+1; continue
            gap=max(abs(np.sort(e[3])-x))
            k='trivial y=x' if gap<1e-4 else ('t<0' if min(e[1],e[2])<0 else 'REAL')
            kinds[k]=kinds.get(k,0)+1
            if k=='REAL' and kinds[k]<4: print(x,e,gap)
print(n,kinds)
