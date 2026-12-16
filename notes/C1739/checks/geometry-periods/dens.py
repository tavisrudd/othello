# density at 0 of skewness g1 for n normals, from characteristic function (Airy), independent of repo
from mpmath import *
import sys
mp.dps=20
def G(v,n):
    f=lambda c: c**(n-5)*exp(n*(v*c*c/2-c**6/24))
    w=1/sqrt(1+abs(v)); 
    return quad(f,[0,w,2*w,4*w,8*w,16*w+3,]) if v<0 else Gp(v,n)
def Gp(v,n):
    f=lambda c: c**(n-5)*exp(n*(v*c*c/2-c**6/24))
    if v<1: return quad(f,[0,0.7,1.4,2.2,3,4])
    c0=sqrt(2)*v**0.25; w=1/sqrt(n*v)
    pts=[0]+[c0+j*w for j in range(-12,13,3) if c0+j*w>0]+[c0+16*w]
    return quad(f,pts)
def dens(n,K=26):
    h=lambda v: airyai(v)**n*G(v,n)
    z=[airyaizero(k) for k in range(1,K+1)]
    g0=lambda y: h(y**(-mpf(4)/3))*mpf(4)/3*y**(-mpf(7)/3)
    Y=mpf(4)**-.75; y0=mpf(10)**-3
    s=quad(h,[z[0],-1,0,1,2,4])+quad(g0,[y0,Y/4,Y/2,Y])+y0*(g0(y0)-(g0(2*y0)-g0(y0))/3*2/3)
    parts=[s]
    for k in range(K-1): parts.append(parts[-1]+quad(h,[z[k+1],(z[k]+z[k+1])/2,z[k]]))
    if n%2:  # alternating: repeated averaging (Euler/cohen)
        p=parts[:]
        ests=[]
        while len(p)>1:
            p=[(a+b)/2 for a,b in zip(p,p[1:])]; ests.append(p[-1])
        S=ests[len(ests)-4]; err=abs(ests[-4]-ests[-6])
    else: # power fit in 1/(4k+ c)
        # tail S-S_k = sum c_j t_k^{-(e+2j)}, t=(4k-1), leading exponent: a^{-(n/4-1)-(n-4)/2}= t^{-(2/3)(3n/4-3)}
        e=mpf(2)/3*(mpf(3*n)/4-3)
        def fit(m,off=0):
            idx=range(K-m-off,K-off)
            A=matrix(m,m);b=matrix(m,1)
            for r,k in enumerate(idx):
                t=mpf(4*(k+1)-1); A[r,0]=1;b[r]=parts[k]
                for j in range(1,m): A[r,j]=-(100/t)**(e+2*(j-1))
            return lu_solve(A,b)[0]
        S=fit(8);err=abs(fit(8)-fit(7))
    J=(2*pi)**(mpf(n)/2)/(2*pi**2)*S
    fp3=J*sqrt(2*pi*n)
    nu=n-1
    E=mpf(2)**(-1.5)*gamma(mpf(nu-3)/2)/gamma(mpf(nu)/2)
    c=fp3/E/sqrt(n)
    return c, err
def P(D,N):
    import sympy
d5=gamma(mpf(1)/8)*gamma(mpf(3)/8)/(6*pi*gamma(mpf(5)/8)*gamma(mpf(7)/8))
from math import gcd
def jac(a,n):
    a%=n;r=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in(3,5): r=-r
        a,n=n,a
        if a%4==3 and n%4==3: r=-r
        a%=n
    return r if n==1 else 0
def chi(a): # Kronecker (-120/a), a>0 coprime
    if gcd(a,120)>1: return 0
    return jac(-120,a)
P=mpf(1)
for a in range(1,120): P*=gamma(mpf(a)/120)**chi(a)
d6=P**0.25/sqrt(640)
for n,ref in((5,d5),(6,d6)):
    v,e=dens(n); print(n,nstr(v,20),'err~',nstr(e,3),'claimed',nstr(ref,20),'diff',nstr(v-ref,3))
