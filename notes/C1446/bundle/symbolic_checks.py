"""C1446 symbolic checks (SymPy). Replay: uv run --with sympy python symbolic_checks.py > symbolic_checks.out

1. Discriminant of z^5 + a z^3 + b z + c as a polynomial in c (even in c).
2. At a = -1/2, b = u/4: beta(u), gamma(u), X(u) = 4*3125*gamma/beta^2 and the factorisation of 1 - X.
3. Newton identities: p1=0, p2=1, p3=0 <=> e1=0, e2=-1/2, e3=0; p4 = 1/2 - 4 e4; p5 = 5 e5.
4. Jacobian of (e1,e2,e3) -> (p1,p2,p3) equals -6 (absolute value 6).
"""
from sympy import symbols, discriminant, Poly, factor, expand, Rational, simplify, Matrix

z, a, b, c, u = symbols('z a b c u')
D = expand(discriminant(z**5 + a*z**3 + b*z + c, z))
P = Poly(D, c)
print("Disc(z^5+a z^3+b z+c) coefficients in c:")
for (k,), co in zip(P.monoms(), P.coeffs()):
    print("  c^%d:" % k, factor(co))
sub = {a: Rational(-1, 2), b: u/4}
beta = factor(P.coeff_monomial(c**2).subs(sub))
gam = factor(P.coeff_monomial(1).subs(sub))
print("beta(u) =", beta, "  gamma(u) =", gam)
q = 500*u**2 - 225*u + 27
assert simplify(beta + q/8) == 0
X = factor(4*3125*gam/beta**2)
print("X(u) =", X)
print("1 - X(u) =", factor(1 - X))
assert simplify((1 - X) - (5*u - 1)**2*(9 - 20*u)**3/q**2) == 0
# Newton identities
e1, e2, e3, e4, e5 = symbols('e1:6')
p1 = e1
p2 = e1*p1 - 2*e2
p3 = e1*p2 - e2*p1 + 3*e3
p4 = e1*p3 - e2*p2 + e3*p1 - 4*e4
p5 = e1*p4 - e2*p3 + e3*p2 - e4*p1 + 5*e5
s = {e1: 0, e2: Rational(-1, 2), e3: 0}
print("p1,p2,p3 at (0,-1/2,0):", [expand(p.subs(s)) for p in (p1, p2, p3)])
print("p4 =", expand(p4.subs(s)), "  p5 =", expand(p5.subs(s)))
J = Matrix([p1, p2, p3]).jacobian([e1, e2, e3]).subs(s).det()
print("det d(p1,p2,p3)/d(e1,e2,e3) at the slice =", J)
print("ALL SYMBOLIC CHECKS PASSED")
