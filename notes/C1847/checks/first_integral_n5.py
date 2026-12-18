# Exact check of the first-integral proof of E|G| = 9d/20 + 4/(3 pi^2 d) at n = 5.
# f = density of T = sum x_i^3 on the centred unit sphere, f' ' '+... = symmetric square.
from sympy import *
t,e=symbols('t e');k=symbols('k');f=Function('f')
P=[(12*k**3+36*k**2+33*k+9)/800, -(58*k**3+261*k**2+393*k+198)/120, (9*k**3+54*k**2+107*k+70)/9]
assert expand(P[0]-3*(k+1)*(2*k+1)*(2*k+3)/800)==0
L=0
for i,p in enumerate(P):
    cur=t**(2*i)*f(t)
    for j,a in enumerate(reversed(Poly(p,k).all_coeffs())):
        L+=a*cur; cur=expand(-(t*diff(cur,t)+cur)/2)
L=expand(L.doit()); c=[simplify(L.coeff(Derivative(f(t),(t,3)))),simplify(L.coeff(Derivative(f(t),(t,2)))),simplify(L.coeff(Derivative(f(t),t))),simplify(L.coeff(f(t)))]
a2,a1,a0=[simplify(x/c[0]) for x in c[1:]]
p=simplify(a2/3); q=simplify((a1-2*p**2-diff(p,t))/4)
print('symmetric square residual:',simplify(a0-4*p*q-2*diff(q,t)))
w=(20*t**2-9)*(30*t**2-1); print('w^2 check:',simplify(diff(w,t)/w-2*p))
F=f(t); Q=w*(2*F*diff(F,t,2)-diff(F,t)**2+2*p*F*diff(F,t)+4*q*F**2)
f3=-(a2*diff(F,t,2)+a1*diff(F,t)+a0*F)
print('dQ/dt on solutions:',simplify(diff(Q,t).doit().subs(Derivative(F,(t,3)),f3)))
# constants: Q(A sqrt|t-c|) = -(A^2/4) lim w/|t-c| up to the sign of w
lam=lambda m:3*(sqrt(Rational(5-m,m))+sqrt(Rational(m,5-m)))/sqrt(5)
M=3/sqrt(20); b=1/sqrt(30)
Aend=(10/(pi*lam(1)))*sqrt(2/lam(1))         # 5 maxima, f ~ Aend sqrt(M-t)
Ab=(20/(pi*lam(2)))*sqrt(2/lam(2))           # 10 saddles, one-sided defect Ab sqrt|t-b|
s=symbols('s',positive=True)
def Qsq(A,c,side):                            # Q of A*sqrt(side*(t-c)) at t->c
    h=A*sqrt(s); d1=side*diff(h,s); d2=diff(h,s,2); tt=c+side*s
    return simplify(limit(simplify(w.subs(t,tt)*(2*h*d2-d1**2+2*p.subs(t,tt)*h*d1+4*q.subs(t,tt)*h**2)),s,0))
CR=Qsq(Aend,M,-1); print('C on (b,M):',CR)
for side in (1,-1): print('jump, defect on side',side,':',Qsq(Ab,b,side))
CL=-Rational(4000,9)/pi**2
fz,fpp=symbols('fz fpp')
Q0=(9*(2*fz*fpp+4*q.subs(t,0)*fz**2)); sol=solve(Q0-CL,fpp)[0]
# recurrence at k=-3/2: residues f(0) at k=-1/2 and f''(0)/2 at k=-3/2
h=-Rational(3,2); x=-(diff(P[0],k).subs(k,h)*fpp/2+diff(P[1],k).subs(k,h)*fz)/P[2].subs(k,h)
print('P1(-3/2)=',P[1].subs(k,h),' E|T| =',expand(x),'->',expand(x.subs(fpp,sol)))
