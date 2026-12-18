# High precision f0(0) and E0|T| (T = p3 on the unit sphere, beta=0) from the exact
# recurrence: c_j = E(1-T^2/M^2)^j, then Richardson in half-integer powers. Then PSLQ.
from mpmath import *
import sys
mp.dps=3200
def run(n,rec,m1,M2,J=7000,K=80,st=40,sp=2):
    mp.dps=3200
    m=[mpf(1),mpf(m1)];R=[[mpf(a)/b for a,b in r] for r in rec]
    ev=lambda r,k:sum(c*mpf(k)**e for e,c in enumerate(r))
    for k in range(J): m.append(-(ev(R[0],k)*m[k]+ev(R[1],k)*m[k+1])/ev(R[2],k))
    x=[m[k]/mpf(M2)**k for k in range(J+1)]
    d=x[:];c=[]                                  # c_j = sum (-1)^i C(j,i) x_i by differences
    for j in range(J+1):
        c.append(d[0]); d=[d[i]-d[i+1] for i in range(len(d)-1)]
    # |T|/M = sum_j w_j (1-T^2/M^2)^j , w_j = (-1/2)_j/j!
    w=mpf(1);S=[];s=mpf(0)
    for j in range(J+1): s+=w*c[j];S.append(s);w*=(mpf(j)-.5)/(j+1)
    js=[J-st*i for i in range(K)]
    def fit(vals,pw):
        A=matrix(K,K);b=matrix(K,1)
        for r,j in enumerate(js):
            b[r]=vals[j]
            for q in range(K): A[r,q]=mpf(j+1)**(-pw(q))
        return lu_solve(A,b)
    M=sqrt(mpf(M2))
    f=lambda K2:None
    g=fit(c,lambda q:mpf(1)/2+mpf(q)/sp)          # c_j ~ f(0) M sqrt(pi/j)
    h=fit(S,(lambda q:mpf(q)/2) if sp==2 else (lambda q:mpf(q)))
    return g[0]/(M*sqrt(pi)),h[0]*M
def fr(s): return [tuple(map(int,(t+'/1').split('/')[:2])) for t in s.split()]
r5=[fr('9/800 33/800 9/200 3/200'),fr('-33/20 -131/40 -87/40 -29/60'),fr('70/9 107/9 6 1')]
r6=[fr('1/45 4/45 1/9 2/45'),fr('-383/180 -4529/1080 -111/40 -37/60'),fr('715/72 503/36 13/2 1')]
f5,x5=run(5,r5,mpf(3)/40,mpf(9)/20,K=50,st=40,sp=1); f6,x6=run(6,r6,mpf(4)/63,mpf(8)/15,K=170,st=24)
mp.dps=150
F5=sqrt(5)*gamma(mpf(1)/8)*gamma(mpf(3)/8)/(6*pi*gamma(mpf(5)/8)*gamma(mpf(7)/8))
from math import gcd
def kron(a,n):
    if n%2==0 and a%2==0: return 0
    r=1;n0=n
    while n%2==0: n//=2; r*= (1 if a%8 in(1,7) else -1)
    a%=n
    if n==1:return r
    while a:
        while a%2==0: a//=2; r*=(-1 if n%8 in(3,5) else 1)
        a,n=n,a
        if a%4==3 and n%4==3:r=-r
        a%=n
    return r if n==1 else 0
Pp=mpf(1)
for a in range(1,120): Pp*=gamma(mpf(a)/120)**kron(-120,a)
F6=sqrt(6)*Pp**(mpf(1)/4)/sqrt(640)
print('n5 f0 err',nstr(f5-F5,5),' E|T|',nstr(x5,45)); print('n6 f0 err',nstr(f6-F6,5),' E|T|',nstr(x6,45))
for a,b,f,x in ((mpf(-896)/323,mpf(89600)/2907,F5,x5),(mpf(-36601200177520913)/3710851743744000,mpf(1009467841466686063)/9895604649984000,F6,x6)): print('f2(0) =',nstr(a*f+b*x,25))
mp.dps=150
print('n5 relation residual',nstr(-300*x5*F5+27*F5**2+400/pi**2,8),'E5 closed',nstr((27*F5**2+400/pi**2)/(300*F5),30))
e6=abs(f6-F6);dg=int(-log10(e6)) if e6>0 else 58
print('n6 digits vs 60-digit constant',dg); open('x6.txt','w').write(nstr(x6,140)+'\n'+nstr(f6,140))
