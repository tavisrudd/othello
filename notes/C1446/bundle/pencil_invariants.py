"""C1446 follow-up: invariants of the cubic pencil G = mu H, G = sqrt5 c (1-c^2-d^2), H = d (1-2d^2).
Projection from the base point (0,0) along d = m c gives y^2 = (mu m - sqrt5)(2 mu m^3 - sqrt5 m^2 - sqrt5).
Prints the binary-quartic discriminant and j(mu), and the Weierstrass cubic after sending the root
m = sqrt5/mu to infinity (X = mu x / sqrt5). Also the c-values where G -/+ H has a double root in d.
Replay: uv run --with sympy python pencil_invariants.py > pencil_invariants.out
"""
from sympy import symbols, sqrt, expand, Poly, factor, simplify, discriminant

m, mu, X, x, c, d = symbols('m mu X x c d')
s5 = sqrt(5)
Q = expand((mu * m - s5) * (2 * mu * m**3 - s5 * m**2 - s5))
P = Poly(Q, m)
a4, a3, a2, a1, a0 = [P.coeff_monomial(m**i) for i in (4, 3, 2, 1, 0)]
I = 12 * a4 * a0 - 3 * a3 * a1 + a2**2
J = 72 * a4 * a2 * a0 + 9 * a3 * a2 * a1 - 27 * a4 * a1**2 - 27 * a0 * a3**2 - 2 * a2**3
print("4I^3-J^2 =", factor(expand(4 * I**3 - J**2)))
print("j(mu) =", factor(simplify(6912 * I**3 / (4 * I**3 - J**2))))
cub = expand(Q.subs(m, s5 / mu + 1 / X) * X**4)
print("Weierstrass cubic (X = mu x/sqrt5), divided by -mu^2/sqrt5:",
      factor(expand(cub.subs(X, mu * x / s5) * (-s5 / mu**2) / mu**2 * 5)))
for sg in (1, -1):
    print("disc_d(G - (%d)H) =" % sg, factor(discriminant(s5 * c * (1 - c**2 - d**2) - sg * d * (1 - 2 * d**2), d)))
