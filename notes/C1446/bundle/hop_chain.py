# C1446: explicit chain u-fibration -> F1 (class D1 = Th1+2Th2+3Th3+2Th4+Th5+2T+Xi0) -> FT on Y = X/S5.
# usage: uv run --with sympy python hop_chain.py
from sympy import *
u,t1,x,m,t2=symbols('u t1 x m t2')
A=-(500*u**2-225*u+27)/8; kap=Rational(3125,4); w=u-Rational(1,4); B=kap*u**3*w**2
e9=u-Rational(9,20)
# hop 1: t1 = (w^2/x - 16/675)/(u-9/20), i.e. x = w^2/s, s = t1 (u-9/20) + 16/675;
#        y = w^2 (u-9/20) Y1 / s^2, Y1^2 = Q(u;t1) quartic, omega_Y = du^dx/y = -du^dt1/Y1
s=t1*e9+Rational(16,675)
Q,rem=div(Poly(expand(s*(w**2+A*s+kap*u**3*s**2)),u),Poly(e9**2,u)); assert rem.is_zero
Q=Q.as_expr(); print('Q(u;t1) =',factor(Q))
def quartic_inv(Q,v):
    P=Poly(Q,v); a4,a3,a2,a1,a0=[P.coeff_monomial(v**k) for k in (4,3,2,1,0)]
    I=expand(12*a4*a0-3*a3*a1+a2**2); J=expand(72*a4*a2*a0+9*a3*a2*a1-27*a4*a1**2-27*a0*a3**2-2*a2**3)
    return I,J
I1,J1=quartic_inv(Q,u)
c4=expand(1296*I1); c6=expand(23328*J1); D=factor(expand((c4**3-c6**2)/1728))
print('F1: I =',factor(I1)); print('F1: J =',factor(J1)); print('F1: Disc =',D)
print('Q(9/20) =',factor(Q.subs(u,Rational(9,20))),' Q(1/4)=',factor(Q.subs(u,Rational(1,4))),' Q(0)=',factor(Q.subs(u,0)),' lead=',factor(Poly(Q,u).LC()))
# hop 2: sections O=(u0,0), P=(9/20, r) with r = (405 t1-16)/(180 sqrt3);  f = (Y1 + a (u-u0))/((u-u0)(u-9/20)), a = 675 t1 r/16
rt3=sqrt(3)
u0=Rational(9,20)-Rational(16,675)/t1
r=(405*t1-16)/(180*rt3); a=675*t1*r/16
K=cancel(Q/(u-u0))
q2,rem=div(Poly(expand((u-u0)*(m*e9-a)**2-K),u),Poly(e9,u)); assert simplify(rem.as_expr())==0
q2=q2.as_expr()
D2=factor(discriminant(q2,u))
print('q2 lead',factor(Poly(q2,u).LC())); print('Delta2(t1,m) =',D2)
Nn=numer(together(D2))
ta=Rational(16,135); tb=Rational(2,135)
print('N(ta,m) =',factor(Nn.subs(t1,ta),extension=rt3)); print('N(tb,m) =',factor(Nn.subs(t1,tb),extension=rt3))
