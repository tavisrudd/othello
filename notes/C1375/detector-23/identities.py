#!/usr/bin/env python3
"""C1375 detector-23: symbolic checks of the manuscript identities the detector recipe uses.

Written from the manuscript formulas only (tower paper imported-geometry.tex, companion
Section 2).  Checks, over Q(theta) / Q(s):
  (I1) (p3 + theta*g3)/2 = P + (3a - theta b) x^2 + L_y y^2 + 2 theta x y w + L_w w^2
       in the coordinates (x_inf,x_0,x_1,x_4,x_2,x_3) = (a+x,a-x,b+y,b-y,-a-b+w,-a-b-w);
  (I2) the leading coefficient of Phi_s;
  (I3) rho_s(u,r) lands on R_t (t = s^2) whenever r^2 = Phi_s(u^2), theta = 6/(s-1);
  (I4) residual-conic discriminant factors as (P + (3a-theta b) x^2)(L_y L_w - theta^2 x^2).
Prints one JSON object; exits nonzero on any failure.
"""
import json
import sys

import sympy as sp

from a5 import A5, ORBIT_O, LABEL_POINTS  # noqa: F401  (ORBIT_O is label triples)

th, s = sp.symbols("theta s")
a, b, x, y, w, v, u, r, lam = sp.symbols("a b x y w v u r lam")

X = [a + x, a - x, b + y, b - y, -a - b + w, -a - b - w]  # labels 0..5
p3 = sum(c**3 for c in X)
g3 = sum(X[i] * X[j] * X[k] for (i, j, k) in ORBIT_O)
P = th * (a**3 + a**2 * b - 2 * a * b**2 - b**3) - 3 * a * b * (a + b)
Ly = th * a + (th + 3) * b
Lw = -(th + 3) * a - 3 * b
rhs = P + (3 * a - th * b) * x**2 + Ly * y**2 + 2 * th * x * y * w + Lw * w**2
ok1 = sp.expand((p3 + th * g3) / 2 - rhs) == 0

m = th**2 + 3 * th + 9
Av = (-3 * v - th - 3) / m
Bv = ((th + 3) * v + th) / m
Pf = sp.Lambda((a, b), th * (a**3 + a**2 * b - 2 * a * b**2 - b**3) - 3 * a * b * (a + b))
Phi = sp.expand(sp.together(-Pf(Av, Bv) - (3 * Av - th * Bv) * v / th**2))
Phi_poly = sp.Poly(sp.numer(sp.together(Phi)), v)
den = sp.denom(sp.together(Phi))
coeffs = [sp.simplify(c / den) for c in Phi_poly.all_coeffs()]
alpha, beta, gamma, delta = coeffs
ok2 = sp.simplify(alpha - th * (th**3 + 3 * th**2 - 27 * th - 54) / m**3) == 0

# (I3): substitute theta = 6/(s-1), t = s^2
t = s**2
d = t - 5
A_R = -27 * d**2 * (t + 3) * (t + 27)
B_R = 54 * d**3 * (t + 27) * (t**2 + 18 * t - 27)
k = 18 * (s**2 + 3) / (s - 1)
sub = {th: 6 / (s - 1)}
al, be, ga, de = [sp.together(c.subs(sub)) for c in (alpha, beta, gamma, delta)]
Xr = k**2 * (al * v + be / 3)
Yr2 = k**6 * al**2 * (al * v**3 + be * v**2 + ga * v + de)  # (k^3 alpha r)^2 with r^2 = Phi(v)
ok3 = sp.simplify(sp.together(Yr2 - (Xr**3 + A_R * Xr + B_R))) == 0

# (I4) residual conic in (lam, y, w): lam^2 (P + (3a - th b) x^2) + Ly y^2 + 2 th x y w + Lw w^2
M = sp.Matrix([[P + (3 * a - th * b) * x**2, 0, 0], [0, Ly, th * x], [0, th * x, Lw]])
ok4 = sp.expand(M.det() - (P + (3 * a - th * b) * x**2) * (Ly * Lw - th**2 * x**2)) == 0

out = {
    "I1_cubic_decomposition": ok1,
    "I2_Phi_leading_coefficient": ok2,
    "I3_rho_lands_on_R_t": ok3,
    "I4_conic_discriminant": ok4,
    "Phi_coefficients_theta": [str(sp.factor(c)) for c in coeffs],
}
print(json.dumps(out, indent=1, sort_keys=True))
sys.exit(0 if all((ok1, ok2, ok3, ok4)) else 1)
