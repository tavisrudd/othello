"""C1354 Stage 2d task 2: exact reduction data of the target fibres (frame-comparison inputs).

For a = 10/3, a' = -19/3 (BST a-line) and t = 5/2 (t-line), prints the p-adic valuations of
the special-point distances a - z, z in {-1 (I_1), -2 (I_4), 2 (double conic / branch), oo},
a + 5 (second branch of t -> a), and of the t-line special values t, t^2 - 1, t^2 + 1,
4t^2 + 3, 3t^2 + 4 (a or a' at a cusp, CM anchor t = +-i), plus the discriminant of the
rescaled BST model and the good-frame model at s = 0.  Exact (sympy).
Replay: uv run -q --with sympy python frames.py
"""
import sympy as sp

R = sp.Rational
a, a2, t = R(10, 3), R(-19, 3), R(5, 2)
assert sp.simplify((2 * t**2 + 5) / (t**2 - 1) - a) == 0 and a + a2 == -3


def vals(x):
    f = sp.factorrat(x)
    return {int(p): int(e) for p, e in f.items() if p != -1}


for name, x in [("a", a), ("a'", a2)]:
    print(f"{name} = {x}:")
    for lab, y in [("a+1", x + 1), ("a+2", x + 2), ("a-2", x - 2), ("a+5", x + 5), ("a", x)]:
        print(f"   {lab:4s} = {str(y):7s} valuations {vals(y)}")
    D = -256 * (x - 2) ** 6 * (x + 1) * (x + 2) ** 4
    print(f"   Delta(BST rescaled) = {D}  -> {vals(D)}")
print(f"t = {t}:")
for lab, y in [("t", t), ("t^2-1", t**2 - 1), ("t^2+1", t**2 + 1), ("4t^2+3", 4 * t**2 + 3), ("3t^2+4", 3 * t**2 + 4)]:
    print(f"   {lab:7s} = {str(y):6s} valuations {vals(y)}")
# good-frame model at s = 0: Y'^2 = X'^3 + 4 X'^2 + 16 X'
A2, A4 = 4, 16
b2, b4, b6, b8 = 4 * A2, 2 * A4, 0, -A4**2
c4 = b2**2 - 24 * b4
Delta = 16 * A4**2 * (A2**2 - 4 * A4)
print(f"E_0' (s=0): c4 = {c4}, Delta = {Delta} = {sp.factorint(Delta)}, j = {sp.Rational(c4**3, Delta)}")
# kappa-hat at the target: kappa^3 = -0.512 (mixed.out) -> -4/5
print("kappa-hat(10/3)^3 candidate (-4/5)^3 =", R(-4, 5) ** 3)
