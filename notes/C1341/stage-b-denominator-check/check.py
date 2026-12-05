"""Exact Gauss-chart identities and reconstruction cutoff."""
from fractions import Fraction
from pathlib import Path
import re

import sympy as sp


def equal(left, right):
    assert sp.cancel(left-right) == 0


z, t, x, y, X = sp.symbols("z t x y X")
r = 1/(z+27)
z_t = t+64/t-11
h_t = t-64/t
equal(h_t**2, (z_t-5)*(z_t+27))
equal(sp.diff(z_t,t), (t**2-64)/t**2)
# Monic numerators certify the all-prime Gauss units directly.
for value in (z_t, z_t+27, h_t, sp.diff(z_t,t)):
    numerator, denominator = sp.fraction(sp.cancel(value))
    assert sp.Poly(numerator,t).LC() == sp.Poly(denominator,t).LC() == 1
print("Gauss cover: h^2=(z-5)(z+27), z, z+27, h and dz/dt are all-prime units")

# Complete the square and translate x in the integral generalized model.
A_g = -(z+243)/(48*(z+27))
B_g = (z**2-486*z-19683)/(864*(z+27)**2)
good = y*y+(x+r)*y-x**3+5*r*x+r+7*r*r
short = (y+(x+r)/2)**2-((x+sp.Rational(1,12))**3
                        +A_g*(x+sp.Rational(1,12))+B_g)
equal(good,short)
equal(-16*(4*A_g**3+27*B_g**2), z**3/(z+27)**4)
print("Good generalized Weierstrass model: discriminant z^3/(z+27)^4")

A_z = -27*(z-5)**2*(z+27)*(z+243)
B_z = 54*(z-5)**3*(z+27)*(z**2-486*z-19683)
# Verify both scaled coefficients without any choice of square-root signs.
equal(A_z.subs(z,z_t), (6*h_t)**4*A_g.subs(z,z_t))
equal(B_z.subs(z,z_t), (6*h_t)**6*B_g.subs(z,z_t))
print("Short-model scaling: X_short=(6h)^2(x+1/12), Y_short=(6h)^3(y+(x+r)/2)")

T,L = X-5,5*X-729
M = L+27*T
Ax = -27*704**2*M*(L+243*T)
Bx = 54*(-704)**3*M*(L**2-486*L*T-19683*T**2)
H = 4*Ax**3+27*Bx**2
bx = sp.cancel(3*(3*Bx*sp.diff(Ax,X)-2*Ax*sp.diff(Bx,X))/(2*H))
equal(bx, 1/(36*T*L*M))
X_z = (5*z-729)/(z-5)
T_z = T.subs(X,X_z)
equal(T_z,-704/(z-5))
equal(Ax, T**4*A_z.subs(z,L/T))
equal(Bx, T**6*B_z.subs(z,L/T))
print("All-prime Higgs computation: b_X=1/(36*T*L*M)")

# Express the pullback of dX_poly/Y_poly as a multiple of dx/(2y+x+r)
# and read off the coefficient on x times the good invariant differential.
T_t = T_z.subs(z,z_t)
x_poly = T_t**2*(6*h_t)**2*(x+sp.Rational(1,12))
y_poly = T_t**3*(6*h_t)**3*(y+(x+r.subs(z,z_t))/2)
omega_scale = sp.cancel(sp.diff(x_poly,x)/y_poly*(2*y+x+r.subs(z,z_t)))
equal(omega_scale,1/(3*h_t*T_t))
eta_scale = sp.cancel(sp.diff(x_poly*omega_scale,x))
equal(eta_scale,12*h_t*T_t)
equal(x_poly*omega_scale,eta_scale*(x+sp.Rational(1,12)))
X_t = X_z.subs(z,z_t)
equal(eta_scale/omega_scale*bx.subs(X,X_t)*sp.diff(X_t,t),-sp.diff(z_t,t)/z_t)
equal(T_t**5/(2*M.subs(X,X_t))*omega_scale**5*sp.diff(X_t,t),
      -sp.diff(z_t,t)/(2*3**5*h_t**7))
print("Integral frame transformation: b_good=−(dz/dt)/z, source=−R(z)(dz/dt)/(2*3^5*h^7)")

candidate = z**5+287*z**4+13810*z**3+278550*z**2+1792125*z+1366875
raw = sp.Poly(sp.cancel(11664*T**5*candidate.subs(z,L/T)),X)
assert raw.domain == sp.ZZ
assert raw.LC() == 223948800000 and raw.eval(27) == 1346200212461322240

period_certificate = Path("../stage-b-periods/certificate.txt")
record = next(line for line in period_certificate.read_text().splitlines()
              if line.startswith("certified least-squares coefficient discrepancy bound:"))
match = re.fullmatch(r".*: \[([0-9.e+-]+) \+/- ([0-9.e+-]+)\]",record)
assert match is not None
normalized_error = sum(Fraction(value) for value in match.groups())
assert normalized_error < Fraction("1.508e-55")
x_errors = [normalized_error*int(raw.LC())*27**(5-i) for i in range(1,5)]
assert max(x_errors) < Fraction("1.795e-38")
assert max(x_errors)*5*10**37 < 1
unreduced_bound = 2*3840*120*60
assert unreduced_bound == 55296000
assert unreduced_bound*max(x_errors) < 1
print("Integer candidate meets both branch values; raw middle-coefficient errors <1.795e−38")
print("Raw denominator 5e37 suffices; conservative filtered-lift bound 55296000")
