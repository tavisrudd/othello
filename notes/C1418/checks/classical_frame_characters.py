# C1418: character checks for the classical-frame remark (characteristic zero).
# Replay: uv run --no-project --with sympy python -I notes/C1418/checks/classical_frame_characters.py
import sympy as sp

q = sp.Symbol('q')


def sym_char(n, qq=q):
    """q-character of Sym^n U for SL_2: q^n + q^(n-2) + ... + q^-n."""
    return sum(qq**(n - 2 * k) for k in range(n + 1))


def plethysm3(chi):
    """Character of Sym^3 V from the character chi(q) of V (Adams operations)."""
    return sp.expand((chi**3 + 3 * chi * chi.subs(q, q**2) + 2 * chi.subs(q, q**3)) / 6)


def plethysm2(chi):
    return sp.expand((chi**2 + chi.subs(q, q**2)) / 2)


# 1. Sym^3(Sym^4 U) = Sym^12 + Sym^8 + Sym^6 + Sym^4 + Sym^0
lhs = plethysm3(sym_char(4))
rhs = sp.expand(sum(sym_char(n) for n in (12, 8, 6, 4, 0)))
assert sp.simplify(lhs - rhs) == 0
# 2. Sym^2(Sym^2 U) = Sym^4 + Sym^0 ; Sym^2(Sym^4 U) = Sym^8 + Sym^4 + Sym^0
assert sp.simplify(plethysm2(sym_char(2)) - sp.expand(sym_char(4) + 1)) == 0
assert sp.simplify(plethysm2(sym_char(4)) - sp.expand(sym_char(8) + sym_char(4) + 1)) == 0

# 3. invariants of the binary icosahedral group 2I in Sym^n U, n = 0, 4, 6, 8, 12
# classes: (rotation angle theta of the eigenvalues e^{+-i theta}, class size)
classes = [(0, 1), (sp.pi, 1), (sp.pi / 2, 30), (2 * sp.pi / 3, 20), (sp.pi / 3, 20),
           (2 * sp.pi / 5, 12), (sp.pi / 5, 12), (4 * sp.pi / 5, 12), (3 * sp.pi / 5, 12)]


def chi_sym(n, th):
    if th == 0:
        return n + 1
    if th == sp.pi:
        return (-1)**n * (n + 1)
    return sp.sin((n + 1) * th) / sp.sin(th)


inv = {n: sp.nsimplify(sp.simplify(sum(sz * chi_sym(n, th) for th, sz in classes) / 120))
       for n in (0, 4, 6, 8, 12)}
assert inv == {0: 1, 4: 0, 6: 0, 8: 0, 12: 1}, inv
# Sym^2 U and Sym^4 U are irreducible for 2I (norm of character = 1)
for n in (2, 4):
    norm = sp.simplify(sum(sz * chi_sym(n, th)**2 for th, sz in classes) / 120)
    assert norm == 1, (n, norm)

# 4. A_5 characters on classes 1, (12)(34), (123), (12345), (13524) with sizes 1, 15, 20, 12, 12
r5 = sp.sqrt(5)
phi, phib = (1 + r5) / 2, (1 - r5) / 2
size = [1, 15, 20, 12, 12]
chi3 = [3, -1, 0, phi, phib]
chi3p = [3, -1, 0, phib, phi]
chi4 = [4, 0, 1, -1, -1]
chi5 = [5, 1, -1, 0, 0]


def ip(a, b):
    return sp.nsimplify(sp.expand(sum(s * x * y for s, x, y in zip(size, a, b)) / 60))


prod = [sp.expand(a * b) for a, b in zip(chi3, chi3p)]
assert ip(prod, chi4) == 1 and ip(prod, chi5) == 1
assert ip(prod, [1] * 5) == 0 and ip(prod, chi3) == 0 and ip(prod, chi3p) == 0
# Sym^2 W = 1 + A (A = chi5) for W = chi3
sq = [sp.expand((a * a + b) / 2) for a, b in zip(chi3, [3, 3, 0, chi3[4], chi3[3]])]
# chi3(g^2): g^2 of an involution is 1, of a 3-cycle is a 3-cycle, 5-cycle class swaps
assert ip(sq, [1] * 5) == 1 and ip(sq, chi5) == 1
# Sym^3 A has two invariants (dim Pi = 2), from chi5(g), chi5(g^2), chi5(g^3)
c5sq = [5, 5, -1, 0, 0]
c5cu = [5, 1, 5, 0, 0]
sym3 = [sp.Rational(1, 6) * (a**3 + 3 * a * b + 2 * c) for a, b, c in zip(chi5, c5sq, c5cu)]
assert sym3 == [35, 3, 2, 0, 0] and ip(sym3, [1] * 5) == 2
print("CLASSICAL FRAME CHARACTERS OK")
