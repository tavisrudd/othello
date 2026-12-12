# C1446: u-fibration data of Y=X/S5 and the 2-neighbor step t=x/(u-1/4) (quartic pencil, invariants, discriminant).
# usage: uv run --with sympy python two_neighbor_hop.py
from sympy import *
u,w,t,x=symbols('u w t x')
# Y: y^2 = x(x^2 + A x + B), from y^2=C(3125C^2+beta C+gamma), x=3125*C scaling: (3125 y)^2 = x(x^2+beta x+3125 gamma)
b=u/4
beta=-(8000*b**2-900*b+27)/8
gam=b**3*(1-16*b)**2
A=expand(beta); B=expand(3125*gam)
print('A',factor(A),'B',factor(B),'A^2-4B',factor(A**2-4*B))
# hop: x = t*w, u = w+1/4 ; Yq^2 = t*( t^2 w + t A + B/w^2 * w )   (B = kappa u^3 w^2)
Aw=expand(A.subs(u,w+Rational(1,4))); Bw=factor(B.subs(u,w+Rational(1,4)))
print('Bw',Bw)
Q=expand(t*(t**2*w + t*Aw + cancel(Bw/w**2)*w))
print('quartic in w:',collect(Q,w))
P=Poly(Q,w); a4,a3,a2,a1,a0=[P.coeff_monomial(w**k) for k in (4,3,2,1,0)]
I=12*a4*a0-3*a3*a1+a2**2
J=72*a4*a2*a0+9*a3*a2*a1-27*a4*a1**2-27*a0*a3**2-2*a2**3
D=factor(4*I**3-J**2)
print('I',factor(I)); print('J',factor(J)); print('Disc',D)
print('j ~',factor(cancel(I**3/(4*I**3-J**2))))
