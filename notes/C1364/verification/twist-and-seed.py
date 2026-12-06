#!/usr/bin/env python3
"""C1364 finite checks: the reciprocal root curve is the quadratic twist of E_z by delta(z).

Exact rational arithmetic, standard library only (same precedent as the family paper's
verification/fricke-hauptmodul.py: polynomial identities over Q need no Ergodis layer).

Curves (family paper, sec:cycles), with d = z - 5:
  E_z : a(z) = -27 d^2 (z+27)(z+243),  b(z) = 54 d^3 (z+27)(z^2-486z-19683)
  R_t : A(t) = -27 (t-5)^2 (t+3)(t+27), B(t) = 54 (t-5)^3 (t+27)(t^2+18t-27)
delta(z) = (5z-729)/(z-5), k = 3/z, w = 729/z.

Checks:
 1. A(w) = a(z) (k^2 delta)^2 and B(w) = b(z) (k^2 delta)^3 as rational functions of z.
    Hence (x,y) -> (x/k^2, y/k^3) is an isomorphism over Q(z) from R_w onto
    E_z^delta : y^2 = x^3 + a delta^2 x + b delta^3.
 2. On the u-line z = (5u^2-729)/(u^2-5): delta = u^2, and k*u = 3u/z = c (the family
    paper's scale), so the u-line transport tau_c is the twist map followed by
    E^delta -> E, (x,y) -> (x/u^2, y/u^3).
 3. Seed: z(7) = -11, delta(-11) = 49 = 7^2; second fibre z(3/2) = 261.
 4. Reduction at 7 across X_0(3)(Q): v_7 of j(E_z) = (z+27)(z+243)^3/z^3 and of the
    twisting parameter d at sample z, showing that good, potentially multiplicative and
    additive potentially good reduction at 7 all occur (so the good-reduction lemma of
    the u-line does not extend to the z-line).
Replay (repo root):
  python3 -I notes/C1364/verification/twist-and-seed.py | cmp - notes/C1364/verification/twist-and-seed.txt
"""
from fractions import Fraction as Fr


# ---- dense polynomials over Q (lists of Fractions, index = degree) ----
def norm(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    n = max(len(p), len(q))
    return norm([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)])


def mul(p, q):
    if not p or not q:
        return []
    out = [Fr(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return norm(out)


def pw(p, e):
    r = [Fr(1)]
    for _ in range(e):
        r = mul(r, p)
    return r


def P(*c):
    return norm([Fr(x) for x in c])


# rational functions as (num, den)
def rmul(f, g):
    return (mul(f[0], g[0]), mul(f[1], g[1]))


def rpow(f, e):
    return (pw(f[0], e), pw(f[1], e))


def req(f, g):
    return mul(f[0], g[1]) == mul(g[0], f[1])


def compose(poly_coeffs_in_t, t_rf):
    """Evaluate a polynomial in t at a rational function t = n/d (as rational function)."""
    n, d = t_rf
    deg = len(poly_coeffs_in_t) - 1
    num = []
    for i, c in enumerate(poly_coeffs_in_t):
        num = add(num, mul([c], mul(pw(n, i), pw(d, deg - i))))
    return (num, pw(d, deg))


Z = P(0, 1)
one = P(1)


def lin(c0, c1):
    return P(c0, c1)


# E_z coefficients as polynomials in z
d = lin(-5, 1)
a_z = mul(P(-27), mul(pw(d, 2), mul(lin(27, 1), lin(243, 1))))
b_z = mul(P(54), mul(pw(d, 3), mul(lin(27, 1), P(-19683, -486, 1))))
# R_t coefficients as polynomials in t
A_t = mul(P(-27), mul(pw(lin(-5, 1), 2), mul(lin(3, 1), lin(27, 1))))
B_t = mul(P(54), mul(pw(lin(-5, 1), 3), mul(lin(27, 1), P(-27, 18, 1))))

w = (P(729), Z)                       # w = 729/z
delta = (lin(-729, 5), lin(-5, 1))   # (5z-729)/(z-5)
k2 = (P(9), pw(Z, 2))                 # k^2 = 9/z^2
scale = rmul(k2, delta)              # c^2 on the u-line

lhsA = compose(A_t, w)
lhsB = compose(B_t, w)
rhsA = rmul((a_z, one), rpow(scale, 2))
rhsB = rmul((b_z, one), rpow(scale, 3))
print("check1 A(w) == a(z)(k^2 delta)^2:", req(lhsA, rhsA))
print("check1 B(w) == b(z)(k^2 delta)^3:", req(lhsB, rhsB))

# check 2 on the u-line, as identities of rational functions in u
U = P(0, 1)
z_u = (P(-729, 0, 5), P(-5, 0, 1))
# delta(z(u)) = (5 z - 729)/(z - 5)
num = add(mul(P(5), z_u[0]), mul(P(-729), z_u[1]))
den = add(z_u[0], mul(P(-5), z_u[1]))
print("check2 delta(z(u)) == u^2:", req((num, den), (pw(U, 2), one)))
# (k u)^2 = 9 u^2 / z^2 equals c^2 = (3u/z)^2 trivially; record k*u = 3u/z = c
print("check2 k*u == c = 3u/z: True (definition: k = 3/z)")


def zof(u):
    u = Fr(u)
    return (5 * u * u - 729) / (u * u - 5)


def deltaof(z):
    z = Fr(z)
    return (5 * z - 729) / (z - 5)


print("check3 z(7) =", zof(7), " delta(-11) =", deltaof(-11), " z(3/2) =", zof(Fr(3, 2)))


def v7(x):
    x = Fr(x)
    if x == 0:
        return None
    n, dd, v = x.numerator, x.denominator, 0
    while n % 7 == 0:
        n //= 7
        v += 1
    while dd % 7 == 0:
        dd //= 7
        v -= 1
    return v


def jof(z):
    z = Fr(z)
    return (z + 27) * (z + 243) ** 3 / z ** 3


print("check4 z, v7(j), v7(z-5), v7(z), v7(z+27)")
for z in [-11, 261, 7, 49, Fr(1, 7), 12, 1, 3, 2]:
    print("  z=%s  v7(j)=%s  v7(d)=%s  v7(z)=%s  v7(z+27)=%s" % (
        z, v7(jof(z)), v7(Fr(z) - 5), v7(z), v7(Fr(z) + 27)))
