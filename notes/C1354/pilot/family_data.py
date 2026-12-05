"""C1354 Stage 1: exact data for the BST family on the a-line and t-line.

Checks (sympy, exact):
  1. Discriminant and c4 of Y^2 = X^3 + A2 X^2 + A4 X (BST (4.1) rescaled by
     c = a^2 - 4), hence Kodaira types at a = -1, -2, 2, oo.
  2. Frame orders of omega = dX/Y at a = 2 and a = oo used in the pole bound.
  3. t-line facts: a(t) = (2t^2+5)/(t^2-1); a(1/t) = -3 - a(t); a(+-i) = -3/2;
     (a-2)(a+5) = 49 t^2/(t^2-1)^2; a(5/2) = 10/3, a(2/5) = -19/3;
     preimages of the singular a-values.
  4. The plane quartic at a = 2 is the double conic, at a = -2 four lines.

Replay: uv run -q --with sympy python family_data.py
"""
import sympy as sp

a, t, x, y, z, s, w = sp.symbols("a t x y z s w")
A2 = 2 * a * (a - 2)
A4 = (a - 2) ** 2 * (a + 2) ** 2
b2, b4 = 4 * A2, 2 * A4
b6, b8 = 0, -A4**2
Delta = sp.factor(-b2**2 * b8 - 8 * b4**3 - 27 * b6**2 + 9 * b2 * b4 * b6)
c4 = sp.factor(b2**2 - 24 * b4)
print("Delta =", Delta)
print("c4    =", c4)
for pt in (-1, -2, 2):
    print(f"a={pt}: ord Delta = {sp.Poly(Delta, a).as_expr().as_poly(a).root_multiplicity if False else sp.roots(sp.Poly(Delta, a))[pt]},"
          f" c4 value = {c4.subs(a, pt)}, ord c4 = {sp.roots(sp.Poly(c4, a)).get(pt, 0)}")
dD, dc4 = sp.degree(Delta, a), sp.degree(c4, a)
print(f"a=oo: ord Delta = 12 - {dD} = {12 - dD}, ord c4 = 4 - {dc4} = {4 - dc4}")

# Frame at a = 2: X = (a-2) X', Y = (a-2)^(3/2) Y' gives a smooth model.
good2 = sp.expand((x**3 + A2.subs(a, a) / (a - 2) * x**2 + A4 / (a - 2) ** 2 * x))
g2 = sp.Poly(sp.simplify(good2.subs(a, 2)), x)
print("model at a=2 after X=(a-2)X':", g2.as_expr(), " disc =", sp.discriminant(g2))
# Frame at oo: X = a^2 X', Y = a^3 Y'
goodinf = sp.expand(x**3 + sp.expand(A2 / a**2) * x**2 + sp.expand(A4 / a**4) * x)
ginf = sp.simplify(goodinf.subs(a, 1 / w))
print("model at a=oo after X=a^2X':", sp.factor(ginf.subs(w, 0)))

at = (2 * t**2 + 5) / (t**2 - 1)
print("a(1/t) + 3 + a(t) =", sp.simplify(at.subs(t, 1 / t) + 3 + at))
print("a(i) =", sp.simplify(at.subs(t, sp.I)))
print("(a-2)(a+5) =", sp.factor((at - 2) * (at + 5)))
print("a(5/2) =", at.subs(t, sp.Rational(5, 2)), " a(2/5) =", at.subs(t, sp.Rational(2, 5)))
print("da/dt =", sp.factor(sp.diff(at, t)))
for val in (-1, -2, 2):
    print(f"a = {val} at t in", sp.solve(sp.Eq(at, val), t))
print("a = oo at t = +-1")

Q0 = x**2 + y**2 + z**2
G = x**2 * y**2 + y**2 * z**2 + z**2 * x**2
F = x**4 + y**4 + z**4 + a * G
print("F(a=2) - Q0^2 =", sp.expand(F.subs(a, 2) - Q0**2))
print("F(a=-2) =", sp.factor(F.subs(a, -2)))
print("F(a=-1) * 2 =", sp.factor(2 * F.subs(a, -1)))
