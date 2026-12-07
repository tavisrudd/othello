#!/usr/bin/env python3
"""C1383 bundle, gap1.py: Riemann-Hurwitz bound for the curve of sections of the
torsor over the quadratic orbits of X_s^+(3) (torsor.md, section 7.1).

Exact and deterministic (standard library).  Computes:
  G1  cycle types of the local generators T (j = oo), ST (j = 0), S (j = 1728)
      on the four lines of F_3^2, the six 2-subsets (X_s^+(3)) and the twelve
      ordered pairs of distinct lines (X_s(3)); genera of X_0(3), X_s^+(3),
      X_s(3) by Riemann-Hurwitz (all 0).
  G2  dim ker(g^k - 1) on Sym^5 F_7^2 for the local linear parts at t = -27, 0, 5
      (g_-27 = [[-1,1],[-3,2]], g_0 = [[1,1],[0,1]], g_5 = -1) and k = 1, 2, 3.
  G3  for each of the two pair covers Y -> X_s^+(3) (pair = the distinguished
      2-subset, or its complement), the point-by-point lower bounds of
      Proposition 7.3 over j = oo, 0, 1728, and the exact total beta with
      2g - 2 >= beta * D.
Conventions: a line of E[3] is fixed by the local generator at a cusp of width
1 exactly when it maps to t = 0 (J_3 ~ 729/t, e = 1), and lies in a 3-cycle
when it maps to t = oo (e = 3); at j = 0 the fixed line maps to t = -27 (e = 1)
and the 3-cycle to t = -3 (e = 3, a point of U, trivial monodromy); at
j = 1728 both points of X_0(3) lie in U.
  G4  the points over j_5 = 16384/5: the four roots of (X+27)(X+3)^3 - j_5 X are
      distinct (so X_0(3), X_s^+(3), X_s(3) are unramified over j_5), exactly one is
      t = 5 and the other three lie in U; the number of the six 2-subsets of lines whose
      fibre in each pair cover contains the line of t = 5 (three for both covers) is
      counted by enumeration and used in G3.
"""
import json
from fractions import Fraction as Fr
from itertools import combinations, permutations

def mat_vec(m, v, p): return ((m[0][0]*v[0] + m[0][1]*v[1]) % p, (m[1][0]*v[0] + m[1][1]*v[1]) % p)
def mat_mul(a, b, p):
    return [[sum(a[i][k]*b[k][j] for k in range(2)) % p for j in range(2)] for i in range(2)]

# ----- G1: level 3
lines = [(1, 0), (0, 1), (1, 1), (1, 2)]
def norm3(v):
    for c in (1, 2):
        w = ((v[0]*c) % 3, (v[1]*c) % 3)
        if w in lines: return w
def act_line(m, L): return lines.index(norm3(mat_vec(m, lines[L], 3)))
S = [[0, -1], [1, 0]]; T = [[1, 1], [0, 1]]; ST = mat_mul(S, T, 3)
gens = {"oo": T, "0": ST, "1728": S}
def orbits(perm, n):
    seen = set(); out = []
    for x in range(n):
        if x in seen: continue
        o = [x]; seen.add(x); y = perm(x)
        while y != x: o.append(y); seen.add(y); y = perm(y)
        out.append(o)
    return out
pairs2 = [frozenset(c) for c in combinations(range(4), 2)]
ordered = list(permutations(range(4), 2))
res = {"G1": {}}
def genus(deg, types):
    return Fr(-2 * deg + sum(deg - len(t) for t in types) + 2, 2)
for name, sets, f in (("lines", list(range(4)), None), ("2-subsets", pairs2, None), ("ordered", ordered, None)):
    types = []
    for j, g in gens.items():
        if name == "lines": perm = lambda x, g=g: act_line(g, x)
        elif name == "2-subsets": perm = lambda x, g=g: pairs2.index(frozenset(act_line(g, a) for a in pairs2[x]))
        else: perm = lambda x, g=g: ordered.index(tuple(act_line(g, a) for a in ordered[x]))
        o = orbits(perm, len(sets))
        types.append(o)
        res["G1"]["%s@%s" % (name, j)] = sorted(len(x) for x in o)
    res["G1"]["genus_" + name] = str(genus(len(sets), types))

# ----- G2: kernels on Sym^5
P = 7
def sym5(g):
    def pm(a, b):
        r = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b): r[i+j] = (r[i+j] + x*y) % P
        return r
    m = [[0]*6 for _ in range(6)]
    for i in range(6):
        p = [1]
        for _ in range(5 - i): p = pm(p, [g[0][0] % P, g[1][0] % P])
        for _ in range(i): p = pm(p, [g[0][1] % P, g[1][1] % P])
        for j in range(6): m[j][i] = p[j] % P
    return m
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
def gpow(g, k):
    r = [[1, 0], [0, 1]]
    for _ in range(k): r = mat_mul(r, g, P)
    return r
lin = {"-27": [[-1, 1], [-3, 2]], "0": [[1, 1], [0, 1]], "5": [[-1, 0], [0, -1]]}
res["G2"] = {}
for name, g in lin.items():
    for k in (1, 2, 3):
        m = sym5(gpow(g, k))
        res["G2"]["dimker_%s^%d" % (name, k)] = 6 - rank([[(m[i][j] - (i == j)) % P for j in range(6)] for i in range(6)])

# ----- local data: (order n, number of points of the 7^6-point torsor fibre
# not in an orbit of length n) for the k-th power of the local monodromy at a
# point of P^1_t; Lemma 4.2 of torsor.md
N = 7 ** 6
def local(tval, k):
    if tval in ("0", "oo"):
        return (1, 0) if k % 7 == 0 else (7, 7)          # at most 7 fixed points
    if tval == "-27":
        return {1: (6, 49), 2: (3, 49), 3: (2, 1)}.get(k % 6, (1, 0))
    if tval == "5":
        return (2, 1) if k % 2 else (1, 0)
    return (1, 0)                                        # a point of U
def contrib(n, short):
    return Fr(0) if n == 1 else (1 - Fr(1, n)) * (1 - Fr(short, N))

# ----- G4: the fibre over j_5 = 16384/5
def pmulq(a, b):
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i+j] += x * y
    return r
def pevalq(a, x):
    r = Fr(0)
    for c in reversed(a): r = r * x + c
    return r
def pderiv(a): return [i * a[i] for i in range(1, len(a))]
def pdivmod(a, b):
    a = list(a); q = [Fr(0)] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and any(a):
        c = a[-1] / b[-1]; k = len(a) - len(b); q[k] = c
        for i, y in enumerate(b): a[i + k] -= c * y
        a.pop()
    while len(a) > 1 and a[-1] == 0: a.pop()
    return q, a
def pgcd(a, b):
    while any(b): a, b = b, pdivmod(a, b)[1]
    return [c / a[-1] for c in a]
j5 = Fr(16384, 5)
Pj = pmulq([Fr(27), Fr(1)], pmulq(pmulq([Fr(3), Fr(1)], [Fr(3), Fr(1)]), [Fr(3), Fr(1)]))
Pj[1] -= j5                                       # (X+27)(X+3)^3 - j_5 X
cub, r5 = pdivmod(Pj, [Fr(-5), Fr(1)])
L5 = 0                                            # label of the line of t = 5 (any label, by symmetry)
res["G4"] = {
    "j5_is_J3(5)": Fr(32 * 8 ** 3, 5) == j5,
    "five_is_root": not any(r5),
    "roots_distinct": len(pgcd(Pj, pderiv(Pj))) == 1,
    "other_roots_avoid_0_5_-27": all(pevalq(cub, Fr(x)) != 0 for x in (0, 5, -27)),
    "points_with_coordinate_t=5": {
        "pair": sum(1 for X in pairs2 if L5 in X),
        "complement": sum(1 for X in pairs2 if L5 not in X)},
}

res["G3"] = {}
lineval = {"oo": {"fixed": "0", "moved": "oo"}, "0": {"fixed": "-27", "moved": "-3"},
           "1728": {"fixed": None, "moved": "U"}}
for cover in ("pair", "complement"):
    total = Fr(-2); rows = []
    for j, g in gens.items():
        lp = lambda x, g=g: act_line(g, x)
        line_orb = {x: len(o) for o in orbits(lp, 4) for x in o}
        pp = lambda x, g=g: pairs2.index(frozenset(act_line(g, a) for a in pairs2[x]))
        for o in orbits(pp, 6):
            X = pairs2[o[0]]; eP = len(o)
            fib = [L for L in range(4) if (L in X) == (cover == "pair")]
            best = Fr(0)
            for L in fib:
                # Y-point (L, X): orbit length under g on pairs (L, X)
                x0 = (L, X); y = x0; ey = 0
                while True:
                    y = (act_line(g, y[0]), frozenset(act_line(g, a) for a in y[1])); ey += 1
                    if y == x0: break
                if ey != eP: continue                    # Y ramified over P: not used
                eL = line_orb[L]
                tval = lineval[j]["fixed" if eL == 1 else "moved"]
                if tval is None: tval = "U"
                n, sh = local(tval, ey // eL)
                best = max(best, contrib(n, sh))
            rows.append([j, sorted(X), eP, str(best)])
            total += best
    # j_5 = 16384/5: the points whose fibre contains the line of t = 5 carry u_5
    n5 = res["G4"]["points_with_coordinate_t=5"][cover]
    total += n5 * contrib(*local("5", 1))
    rows.append(["16384/5", "%d points with coordinate t=5" % n5, 1, str(contrib(*local("5", 1)))])
    res["G3"][cover] = {"rows": rows, "beta": str(total), "beta_float": float(total),
                        "beta_equals_12/7-2/7^5": total == Fr(12, 7) - Fr(2, 7 ** 5)}
print(json.dumps(res, sort_keys=True, indent=1))
