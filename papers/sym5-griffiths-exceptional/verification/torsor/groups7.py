#!/usr/bin/env python3
"""groups7.py: finite group checks at level 7 for the torsor (standard library only;
deterministic JSON on stdout).

T  The monodromy lemma with the exact conjugacy classes: g_0 in the SL_2(F_7)-class of
   [[1,1],[0,1]], g_oo in the class of [[1,3],[0,1]], g_5 = -1, g_-27 of trace 1, with
   g_0 g_oo g_5 g_-27 = 1 or g_oo g_0 g_5 g_-27 = 1.  Counts the tuples and checks that
   each generates SL_2(F_7).  (tuples.py enumerates a superset: both u, u' over all 48
   nontrivial unipotents.)
H  Group facts and arithmetic behind the gonality bound for the affine monodromy group:
   the only involution of SL_2(F_7) is -1; the element orders of
   SL_2(F_7) and of G = F_7^6 x| SL_2(F_7) (computed on Sym^5); 5 does not divide |G|;
   the hyperbolic signatures with -chi < 1/6 (h = 0, three periods, periods <= 100;
   the proof by hand covers all periods); the bounds d >= 3 (84) and
   d >= 6 (12); the Castelnuovo-Severi induction inequality on a grid (checked).
"""
import json
from fractions import Fraction as Fr
from itertools import product

P = 7
def mul(a, b, p=P):
    return ((a[0]*b[0] + a[1]*b[2]) % p, (a[0]*b[1] + a[1]*b[3]) % p,
            (a[2]*b[0] + a[3]*b[2]) % p, (a[2]*b[1] + a[3]*b[3]) % p)
I = (1, 0, 0, 1); M1 = (P - 1, 0, 0, P - 1)
GL = [g for g in product(range(P), repeat=4) if (g[0]*g[3] - g[1]*g[2]) % P]
SL = [g for g in GL if (g[0]*g[3] - g[1]*g[2]) % P == 1]
inv = {g: next(h for h in GL if mul(g, h) == I) for g in GL}
tr = lambda g: (g[0] + g[3]) % P
det = lambda g: (g[0]*g[3] - g[1]*g[2]) % P
def conj_class(x):
    return sorted({mul(mul(h, x), inv[h]) for h in SL})
def gen_order(gens):
    seen = {I}; frontier = [I]
    while frontier:
        nxt = []
        for x in frontier:
            for g in gens:
                y = mul(g, x)
                if y not in seen: seen.add(y); nxt.append(y)
        frontier = nxt
    return len(seen)
def order(g):
    n, x = 1, g
    while x != I: x = mul(x, g); n += 1
    return n
out = {}

# ---------------------------------------------------------------- T
c0 = conj_class((1, 1, 0, 1)); coo = conj_class((1, 3, 0, 1))
tuples = bad = 0
for u, up in product(c0, coo):
    for prod in (mul(mul(u, up), M1), mul(mul(up, u), M1)):
        h = inv[prod]
        if tr(h) != 1: continue
        tuples += 1
        if gen_order([u, up, M1, h]) != 336: bad += 1
out["T_class_sizes"] = [len(c0), len(coo)]
out["T_classes_distinct"] = not set(c0) & set(coo)
out["T_true_class_tuples"] = tuples
out["T_true_class_tuples_not_generating"] = bad

# ---------------------------------------------------------------- H
out["H_involutions_of_SL2F7"] = [list(g) for g in SL if order(g) == 2]
out["H_element_orders_SL2F7"] = sorted({order(g) for g in SL})
# Sym^5 (x) det^-2 as 6x6 matrices; orders of affine elements (v, h): order(h) * (1 or 7)
def sym5(g):
    def pm(a, b):
        r = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b): r[i+j] = (r[i+j] + x*y) % P
        return r
    m = [[0]*6 for _ in range(6)]
    for i in range(6):                       # image of e1^(5-i) e2^i
        q = [1]
        for _ in range(5 - i): q = pm(q, [g[0], g[2]])   # g e1 = g00 e1 + g10 e2
        for _ in range(i): q = pm(q, [g[1], g[3]])       # g e2 = g01 e1 + g11 e2
        s = pow(det(g), (P - 1) - 2, P)                 # det^-2
        for j in range(6): m[j][i] = q[j] * s % P
    return m
def mat_mul6(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(6)) % P for j in range(6)] for i in range(6)]
def rank(m):
    m = [r[:] for r in m]; rk = 0
    for c in range(len(m[0])):
        piv = next((r for r in range(rk, len(m)) if m[r][c] % P), None)
        if piv is None: continue
        m[rk], m[piv] = m[piv], m[rk]
        iv = pow(m[rk][c], P - 2, P); m[rk] = [x*iv % P for x in m[rk]]
        for r in range(len(m)):
            if r != rk and m[r][c]: f = m[r][c]; m[r] = [(x - f*y) % P for x, y in zip(m[r], m[rk])]
        rk += 1
    return rk
aff_orders = set()
for g in SL:
    n = order(g); M = sym5(g)
    # (v, g)^n = (S v, 1) with S = 1 + M + ... + M^(n-1); order n iff S = 0 on V for all v,
    # and the order is 7n for some v iff S != 0.
    S = [[int(i == j) for j in range(6)] for i in range(6)]; Mk = S
    for _ in range(n - 1):
        Mk = mat_mul6(Mk, M); S = [[(S[i][j] + Mk[i][j]) % P for j in range(6)] for i in range(6)]
    aff_orders.add(n)
    if rank(S) > 0: aff_orders.add(7 * n)
out["H_element_orders_G"] = sorted(aff_orders)
G_order = 7 ** 6 * 336
out["H_5_divides_G"] = G_order % 5 == 0
sigs = []
for a in range(2, 101):
    for b in range(a, 101):
        for c in range(b, 101):
            chi = 1 - Fr(1, a) - Fr(1, b) - Fr(1, c)
            if 0 < chi < Fr(1, 6): sigs.append((a, b, c))
fam23 = [s for s in sigs if s[:2] == (2, 3)]
out["H_triangle_sigs_chi_lt_1/6_without_2"] = [list(s) for s in sigs if s[0] != 2]
out["H_triangle_sigs_chi_lt_1/6_with_2_not_(2,3,c)"] = [list(s) for s in sigs if s[0] == 2 and s[:2] != (2, 3)]
out["H_triangle_sigs_(2,3,c)_are_c>=7"] = [s[2] for s in fam23] == list(range(7, 101))
four = [min(2 - sum(Fr(1, x) for x in s) for s in product(range(2, 30), repeat=4)
            if 2 - sum(Fr(1, x) for x in s) > 0)]
out["H_min_positive_-chi_four_periods"] = str(four[0])
def dmin(const):
    d = 1
    while not (const * (336 * d) ** 2 > G_order): d += 1
    return d
out["H_gonality_bound_84"] = dmin(84)
out["H_gonality_bound_12"] = dmin(12)
out["H_7^6/(12*336)"] = str(Fr(7 ** 6, 12 * 336))
ok = True
for N in range(1, 40):
    for n in range(1, 40):
        g = (N - 1) ** 2
        ok &= n * g + (n - 1) * (n * N - 1) <= (n * N - 1) ** 2
out["H_CS_induction_grid_N<40_n<40"] = ok

print(json.dumps(out, sort_keys=True, indent=1))
