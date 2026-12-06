"""C1354 Stage 2c, Task 1: exact reduction data for the finite height matrix.

Checks, for a = 10/3 (cycle A) and a' = -19/3 (source of cycle B):
  * reduction of the BST quartic at 13 and at 3 (two conics / four lines /
    trinodal quartic) and the node thicknesses;
  * valuations of the discriminant of the rescaled BST model, minimality,
    and the node of the reduced cubic;
  * the valuation of X = c (y/z)^2 (and its cyclic images) at the generic
    point of every reduction component, which places the vertex images on
    the Tate skeleton (report-stage2c.org section 1).

Replay: uv run -q --with sympy python finite_tropical.py
"""
import sympy as sp

x, y, z, a, X = sp.symbols("x y z a X")
G = x**2 * y**2 + y**2 * z**2 + z**2 * x**2
F = x**4 + y**4 + z**4 + a * G


def v(r, p):
    r = sp.Rational(r)
    if r == 0:
        return sp.oo
    return sp.multiplicity(p, r.p) - sp.multiplicity(p, r.q)


def model(aval):
    A2 = 2 * aval * (aval - 2)
    A4 = (aval - 2) ** 2 * (aval + 2) ** 2
    Delta = -256 * (aval - 2) ** 6 * (aval + 1) * (aval + 2) ** 4
    c4 = 16 * (aval - 2) ** 2 * (aval**2 - 12 * aval - 12)
    return A2, A4, Delta, c4


for name, aval in (("A: a=10/3", sp.Rational(10, 3)), ("B source: a'=-19/3", sp.Rational(-19, 3))):
    print("==", name)
    A2, A4, Delta, c4 = model(aval)
    c = aval**2 - 4
    for p in (13, 3):
        vD, vc4, vc = v(Delta, p), v(c4, p), v(c, p)
        # minimal rescaling exponent k: Delta / u^12 with u = p^k
        k = sp.floor(sp.Rational(vD, 12)) if vc4 >= 4 * sp.floor(sp.Rational(vD, 12)) else None
        print(f" p={p}: v(Delta)={vD}, v(c4)={vc4}, v(c=a^2-4)={vc}, minimal shift u=p^{k}, "
              f"v(Delta_min)={vD - 12 * k}")
    # reduction of the quartic
    print("  v13(a+1) =", v(aval + 1, 13), " v13(a+2) =", v(aval + 2, 13), " v3(a) =", v(aval, 3))

# 13: a = -1 gives two conics over F_13 (omega = 3), a = -2 gives four lines
w13 = 3
assert (w13**3 - 1) % 13 == 0 and w13 % 13 != 1
K1 = x**2 + w13 * y**2 + w13**2 * z**2
K2 = x**2 + w13**2 * y**2 + w13 * z**2
diff = sp.Poly(sp.expand(F.subs(a, -1) - K1 * K2), x, y, z, modulus=13)
print("13, a=-1: F = K1*K2 mod 13 :", diff.is_zero)
lines = sp.factor(F.subs(a, -2))
print("a=-2: F =", lines)
for node in [(1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)]:
    sub = dict(zip((x, y, z), node))
    print("  conic node", node, " K1=K2=0:", (K1.subs(sub) % 13, K2.subs(sub) % 13),
          " G(node) mod 13 =", G.subs(sub) % 13)
for node in [(1, -1, 0), (1, 1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)]:
    sub = dict(zip((x, y, z), node))
    print("  line node", node, " G(node) =", G.subs(sub))
# 3: v3(a) = -1, scaled quartic F/a -> G mod 3, nodes at coordinate points
for node in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]:
    sub = dict(zip((x, y, z), node))
    print("  trinodal node", node, " grad G =", [sp.diff(G, t_).subs(sub) for t_ in (x, y, z)],
          " (x^4+y^4+z^4)(node) =", (x**4 + y**4 + z**4).subs(sub))

# Nodes of the reduced minimal cubic and the image of generic component points
print("13, a=-1 cubic:", sp.factor(X**3 + 6 * X**2 + 9 * X), " (node X=-3); X = c (y/z)^2 with v13(c)=0 is a generic unit")
print("13, a=-2 cubic:", sp.factor(X**3 + 16 * X**2), " (node X=0); X = c (y/z)^2 with v13(c)=1")
print("3, v(a)=-1, after X = a^2 X'': X''^3 + 2(1-2/a) X''^2 + (1-2/a)^2 (1+2/a)^2 X'' ->",
      sp.factor(X**3 + 2 * X**2 + X), " mod 3 (node X''=-1); X'' = (1-4/a^2)(y/z)^2 generic unit")
