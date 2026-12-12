# C1446: Kodaira types from (ord c4, ord c6, ord Delta) (Tate's table, characteristic 0) for
#  (a) the u-fibration y^2 = x(x^2+A x+B) of Y = X/S5, (b) the 2-neighbour quartic pencil t = x/(u-1/4).
# usage: uv run --with sympy python tate_check.py
from sympy import *
u,t,w=symbols('u t w')
def kod(a,b,d):
    if a>=4 and b>=6 and d>=12: return 'NON-MINIMAL'
    if d==0: return 'I0'
    if a==0: return 'I%d'%d
    if (b==1 and d==2): return 'II'
    if (a==1 and d==3): return 'III'
    if (b==2 and d==4): return 'IV'
    if a>=2 and b>=3 and d==6: return 'I0*'
    if a==2 and b==3 and d>6: return 'I%d*'%(d-6)
    if b==4 and d==8: return 'IV*'
    if a==3 and d==9: return 'III*'
    if b==5 and d==10: return 'II*'
    return '?'
def table(c4,c6,D,v,name):
    print(name)
    for f,_ in factor_list(D)[1]:
        P=Poly(f,v)
        def o(g):
            g=Poly(g,v); k=0
            if g.is_zero: return 99
            while True:
                q,r=div(g,P)
                if not r.is_zero: return k
                g=q; k+=1
        a,b,d=o(c4),o(c6),o(D)
        print('  ',f,'= 0 :',(a,b,d),kod(a,b,d),'(x%d points)'%P.degree())
    a,b,d=8-Poly(c4,v).degree(),12-Poly(c6,v).degree(),24-Poly(D,v).degree()
    print('   infinity :',(a,b,d),kod(a,b,d))
b_=u/4
A=expand(-(8000*b_**2-900*b_+27)/8); B=expand(3125*b_**3*(1-16*b_)**2)
# y^2 = x^3 + A x^2 + B x
c4=expand(16*(A**2-3*B)); c6=expand(-32*A*(2*A**2-9*B)); D=expand(16*B**2*(A**2-4*B))
assert expand(c4**3-c6**2-1728*D)==0
table(c4,c6,D,u,'(a) u-fibration')
Aw=expand(A.subs(u,w+Rational(1,4))); Bw=factor(B.subs(u,w+Rational(1,4)))
Q=Poly(expand(t*(t**2*w+t*Aw+cancel(Bw/w**2)*w)),w)
a4,a3,a2,a1,a0=[Q.coeff_monomial(w**k) for k in (4,3,2,1,0)]
I=expand(12*a4*a0-3*a3*a1+a2**2); J=expand(72*a4*a2*a0+9*a3*a2*a1-27*a4*a1**2-27*a0*a3**2-2*a2**3)
# Jacobian y^2 = x^3 - 27 I x - 27 J : c4 = 1296 I, c6 = 23328 J (up to the standard constants)
c4=expand(1296*I); c6=expand(23328*J); D=expand((c4**3-c6**2)/1728)
table(c4,c6,D,t,'(b) quartic pencil t = x/(u-1/4)')
# (c) Gamma_1(8) universal curve, Kubert/Tate normal form y^2+(1-c)xy-by = x^3-bx^2, b=(2d-1)(d-1), c=b/d,
#     scaled by (x,y)->(x/d^2,y/d^3) to polynomial coefficients of K3 degrees.
d=symbols('d')
bb=(2*d-1)*(d-1); a1=expand(d-bb); a2=expand(-bb*d**2); a3=expand(-bb*d**3); a4=0; a6=0
b2=a1**2+4*a2; b4=2*a4+a1*a3; b6=a3**2+4*a6; b8=a1**2*a6+4*a2*a6-a1*a3*a4+a2*a3**2-a4**2
c4=expand(b2**2-24*b4); c6=expand(-b2**3+36*b2*b4-216*b6); D=expand(-b2**2*b8-8*b4**3-27*b6**2+9*b2*b4*b6)
assert expand(c4**3-c6**2-1728*D)==0
table(c4,c6,D,d,'(c) Gamma_1(8) universal curve (8-torsion point (0,0))')
# (d) Rogers-Wan-Zucker surface: Jacobian of z^2=(1+k)(1-t^2)(1-k^2 t^2) as quartic in t
k,tt=symbols('k tt')
Q=Poly(expand((1+k)*(1-tt**2)*(1-k**2*tt**2)),tt)
q4,q3,q2,q1,q0=[Q.coeff_monomial(tt**j) for j in (4,3,2,1,0)]
I=expand(12*q4*q0-3*q3*q1+q2**2); J=expand(72*q4*q2*q0+9*q3*q2*q1-27*q4*q1**2-27*q0*q3**2-2*q2**3)
c4=expand(1296*I); c6=expand(23328*J); D=expand((c4**3-c6**2)/1728)
table(c4,c6,D,k,'(d) Rogers-Wan-Zucker surface, k-fibration')
