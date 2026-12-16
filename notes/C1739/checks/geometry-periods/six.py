from mpmath import *
mp.dps=40
def H(t):
    z=10*t*t
    P=z*(z-5)*(z-32);Pp=(z-5)*(z-32)+z*(z-32)+z*(z-5)
    F=5*z**3+40*z*z-640*z+2304;Fp=15*z*z+80*z-640
    G=(10*z*z-200*z+480)*F-3*P*Fp
    N=z**3*(z-5)**2*(z-32)**5
    v=(1-G/(10*F**1.5))/2
    return 5/(sqrt(3)*F**0.25)*hyp2f1(mpf(1)/6,mpf(5)/6,1,v)
a=1/sqrt(mpf(2));b=4/sqrt(mpf(5))
def Q(w):
    # substitute t = a -+ e^{-u} near saddle; integrate log singularity
    r=0
    for sg,L in((-1,a),(1,b-a)):
        r+=quad(lambda u:w(a+sg*L*exp(-u))*H(a+sg*L*exp(-u))*L*exp(-u),[0,0.5,1,2,4,8,16,30,42])
    return r
f0=Q(lambda t:1);tot=2*Q(lambda t:t);m2=2*Q(lambda t:t**3/3)
print('f(0) from H',nstr(f0,20),'total mass',nstr(tot,20),'m2 err',nstr(m2-mpf(8)/21,3))
# L: (A u')'+B u=0, analytic at a; frobenius series then Taylor via mp odefun
A=lambda t:t*(t*t-mpf(1)/2)*(t*t-mpf(16)/5); B=lambda t:(35*t**3-40*t)/9
import sympy as sp
x=sp.symbols('x'); 
def ser(r,M=160):
    T=x+r
    Ac=[sp.N(c,60) for c in sp.Poly(sp.expand(T*(T**2-sp.Rational(1,2))*(T**2-sp.Rational(16,5))),x).all_coeffs()[::-1]]
    Bc=[sp.N(c,60) for c in sp.Poly(sp.expand((35*T**3-40*T)/9),x).all_coeffs()[::-1]]
    Ac=[mpf(str(c)) for c in Ac];Bc=[mpf(str(c)) for c in Bc]
    u=[mpf(1)]
    for m in range(1,M):
        s=0
        for i in range(2,6):
            if m+1-i>=0: s-=m*Ac[i]*(m+1-i)*u[m+1-i]
        for i in range(0,4):
            if m-1-i>=0: s-=Bc[i]*u[m-1-i]
        u.append(s/(Ac[1]*m*m))
    return u
u=ser(1/sp.sqrt(2))
# radius of convergence .707 (to 0): integrate to a/2 left, then ODE series about regular point
def ev(u,h): return polyval(u[::-1],h)
h=-a/2; I=-sum(c*h**(k+1)/(k+1) for k,c in enumerate(u))
U=ev(u,h); V=sum(k*c*h**(k-1) for k,c in enumerate(u) if k)
# match to basis at 0: u = alpha U0 + beta(U0 log t + w)
t1=a/2
u0=ser(sp.Integer(0))
# second solution W=U0*log t + sum w_m t^m : solve by integrating numerically
y=odefun(lambda t,Y:[Y[1],-((5*t**4-3*t*t*(mpf(37)/10)+mpf(8)/5)*Y[1]+B(t)*Y[0])/A(t),Y[0]],t1,[U,V,0]) if 0 else None
# use log variable s=-log(t/t1)
def rhs(s,Y):
    t=t1*exp(-s); return [-t*Y[1]]
E0=ev(u0,t1);E0p=sum(k*c*t1**(k-1) for k,c in enumerate(u0) if k)
g=lambda t:1/(A(t)*ev(u0,t)**2)-mpf(5)/8/t
w=lambda t:ev(u0,t)*(mpf(5)/8*log(t/t1)+quad(g,[t1,t]))
wp1=1/(A(t1)*E0) # derivative at t1, since w(t1)=0
al=U/E0; be=(V-al*E0p)/wp1
I+=al*sum(c*t1**(k+1)/(k+1) for k,c in enumerate(u0))+be*quad(w,[0,t1/1000,t1/50,t1/5,t1])
L=I*5/9
print('L',nstr(L,20),'sqrt(5/6)d',nstr(sqrt(mpf(5)/6)*mpf('0.6891004299373387868'),20))
