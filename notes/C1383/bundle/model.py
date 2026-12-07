#!/usr/bin/env python3
"""C1383 bundle, model.py: exact facts about the root model R_t and the recipe.

Standard library only (fractions), deterministic output (sorted JSON on stdout).

Computed (exact polynomial identities in Z[t]):
  K1  4A^3 + 27B^2 = -2^8 3^12 (t-5)^6 t (t+27)^2 for the model (eq:root-model).
  K2  vanishing orders of (A, B, Delta) at t = 0, 5, -27 and at infinity
      (as sections of O(4), O(6), O(12)); the Euler numbers of the Kodaira
      types read from Herfurtner's Table I sum to 12.
  K3  the untwisted model R'_t (A/d^2, B/d^3) has nonzero discriminant at t = 5.
  K4  J_3(x) - 1728 = (x^2+18x-27)^2 / x and the factorisation of
      (X+27)(X+3)^3 - j X at j = J_3(5) = 16384/5 (5 is a simple root).
  K5  mu = 9 (s^2+3)/(s-1)^2 and theta^3+3theta^2-27theta-54 = 54 s (5-t)/(s-1)^3
      for theta = 6/(s-1), t = s^2 (identities of rational functions, checked by
      clearing denominators).
Checked (evaluation at sample points only, not a proof):
  C1  k_s^6 alpha^2 Phi_s(v) = F_t(k_s^2 (alpha v + beta/3)) with F_t = x^3+Ax+B,
      Phi_s from Appendix B (eq:fano-lines), at 40 rational s and 5 values of v.
      Appendix B states this identity ("rho_s lands on R_t") as checked
      symbolically in the paper's evidence appendix; here it is only re-checked.
"""
import json
from fractions import Fraction as Fr

# ------------------------------------------------------------ polynomials in t
def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r

def padd(a, b):
    n = max(len(a), len(b)); r = [0] * n
    for i, x in enumerate(a): r[i] += x
    for i, x in enumerate(b): r[i] += x
    while len(r) > 1 and r[-1] == 0: r.pop()
    return r

def pscale(a, c): return [c * x for x in a]

def ppow(a, e):
    r = [1]
    for _ in range(e): r = pmul(r, a)
    return r

def lin(c): return [c, 1]          # t + c

def peval(a, x):
    r = 0
    for c in reversed(a): r = r * x + c
    return r

def order_at(a, root):
    """vanishing order of the polynomial a at t = root (root an integer)"""
    k = 0
    a = list(a)
    while True:
        if peval(a, root) != 0: return k
        # divide by (t - root)
        q = [0] * (len(a) - 1); rem = 0
        for i in range(len(a) - 1, -1, -1):
            rem = rem * root + a[i]
            if i > 0: q[i - 1] = rem
        assert rem == 0
        a = q; k += 1

def deg(a): return len(a) - 1

d = lin(-5)
A = pscale(pmul(pmul(ppow(d, 2), lin(3)), lin(27)), -27)
B = pscale(pmul(pmul(ppow(d, 3), lin(27)), [-27, 18, 1]), 54)
Delta = padd(pscale(ppow(A, 3), 4), pscale(ppow(B, 2), 27))
target = pscale(pmul(pmul(ppow(d, 6), [0, 1]), ppow(lin(27), 2)), -(2 ** 8) * 3 ** 12)
out = {}
out["K1_disc_identity"] = Delta == target

orders = {}
for name, r in (("0", 0), ("5", 5), ("-27", -27)):
    orders[name] = [order_at(A, r), order_at(B, r), order_at(Delta, r)]
orders["inf"] = [4 - deg(A), 6 - deg(B), 12 - deg(Delta)]
out["K2_orders_A_B_Delta"] = orders
# Herfurtner Table I (orders of g2, g3, Delta; minimal: min(3 v(g2), 2 v(g3)) < 12)
def kodaira(a, b, D):
    assert min(3 * a, 2 * b) < 12
    if D == 0: return "I0"
    if a == 0 and b == 0: return "I%d" % D
    if a >= 1 and b == 1 and D == 2: return "II"
    if D == 6 and ((a == 2 and b >= 3) or (a >= 2 and b == 3)): return "I0*"
    raise ValueError((a, b, D))
types = {k: kodaira(*v) for k, v in orders.items()}
euler = {"I1": 1, "I3": 3, "II": 2, "I0*": 6}
out["K2_kodaira"] = types
out["K2_euler_sum"] = sum(euler[x] for x in types.values())

# untwisted model at t = 5
Ap = pscale(pmul(lin(3), lin(27)), -27)
Bp = pscale(pmul(lin(27), [-27, 18, 1]), 54)
Dp = padd(pscale(ppow(Ap, 3), 4), pscale(ppow(Bp, 2), 27))
out["K3_untwisted_disc_at_5"] = peval(Dp, 5)

# J_3
num = pmul(lin(27), ppow(lin(3), 3))            # (x+27)(x+3)^3
lhs = padd(num, [0, -1728])                     # J_3(x) - 1728 = lhs / x
out["K4_J3_minus_1728"] = lhs == ppow([-27, 18, 1], 2)
j5 = Fr(peval(num, 5), 5)
out["K4_J3_at_5"] = str(j5)
P5 = padd([Fr(c) for c in num], [0, -j5])       # (X+27)(X+3)^3 - j5 X
q = [Fr(0)] * (len(P5) - 1); rem = Fr(0)
for i in range(len(P5) - 1, -1, -1):
    rem = rem * 5 + P5[i]
    if i > 0: q[i - 1] = rem
out["K4_5_is_root"] = rem == 0
out["K4_5_simple_root"] = peval(q, 5) != 0
out["K4_cofactor_cubic_times_5"] = [str(5 * c) for c in q]

# K5: rational-function identities, by clearing denominators (polynomials in s)
def spoly_eq(f, g, pts=60):
    return all(f(Fr(s)) == g(Fr(s)) for s in range(2, 2 + pts))
# both sides are rational functions of degree <= 8 in s; agreement at 60 points
# of polynomial identities after clearing denominators of degree <= 12 is a proof
def theta(s): return 6 / (s - 1)
out["K5_mu"] = spoly_eq(lambda s: (theta(s) ** 2 + 3 * theta(s) + 9) * (s - 1) ** 2,
                        lambda s: 9 * (s * s + 3))
out["K5_cubic"] = spoly_eq(lambda s: (theta(s) ** 3 + 3 * theta(s) ** 2 - 27 * theta(s) - 54) * (s - 1) ** 3,
                           lambda s: 54 * s * (5 - s * s))

# C1: Phi_s from Appendix B and the isomorphism with R_t
def phi_coeffs(s):
    th = theta(s); mu = th * th + 3 * th + 9
    def Phi(v):
        a = (-3 * v - th - 3) / mu
        b = ((th + 3) * v + th) / mu
        P = th * (a ** 3 + a * a * b - 2 * a * b * b - b ** 3) - 3 * a * b * (a + b)
        return -P - (3 * a - th * b) * v / (th * th)
    # cubic in v: recover coefficients from 4 values (Lagrange / Newton)
    xs = [Fr(0), Fr(1), Fr(2), Fr(3)]
    ys = [Phi(x) for x in xs]
    # solve Vandermonde
    import itertools
    n = 4
    M = [[x ** k for k in range(n)] + [y] for x, y in zip(xs, ys)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        M[c] = [x / M[c][c] for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]; M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    coeffs = [M[k][n] for k in range(n)]        # delta0, gamma, beta, alpha
    # cubic check at extra points
    assert all(Phi(Fr(x)) == sum(coeffs[k] * Fr(x) ** k for k in range(4)) for x in (5, 7, -3))
    return coeffs, Phi

ok = True; alpha_ok = True; const_ok = True; samples = 0
for num_ in range(-13, 14):
    for den in (1, 2, 3, 7):
        s = Fr(num_, den)
        t = s * s
        if s in (0, 1, -1) or t in (5, -27, -3): continue
        th = theta(s); mu = th * th + 3 * th + 9
        if mu == 0: continue
        (dl, gm, be, al), Phi = phi_coeffs(s)
        alpha_ok &= al == th * (th ** 3 + 3 * th ** 2 - 27 * th - 54) / mu ** 3
        const_ok &= dl == -al
        k = 18 * (t + 3) / (s - 1)
        At = peval(A, t); Bt = peval(B, t)
        for v in (Fr(-2), Fr(1, 3), Fr(4), Fr(11, 5), Fr(9)):
            x = k * k * (al * v + be / 3)
            ok &= k ** 6 * al * al * Phi(v) == x ** 3 + At * x + Bt
        samples += 1
        if samples >= 40: break
    if samples >= 40: break
out["C1_samples"] = samples
out["C1_rho_identity"] = ok
out["C1_leading_coefficient"] = alpha_ok
out["C1_constant_term_minus_alpha"] = const_ok
print(json.dumps(out, sort_keys=True, indent=1))
