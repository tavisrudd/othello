#!/usr/bin/env python3
"""C1375 detector-23: smoothness of the reduced cubic V_theta over the algebraic closure of F_23.

On P(H) use coordinates X_0..X_4 with X_5 = -(X_0+...+X_4).  V is smooth iff the five partials
of the restricted cubic have no common nonzero zero, i.e. iff their ideal is primary to the
irrelevant ideal: for each variable some power of it is a leading monomial of the reduced
Groebner basis (grevlex).  Since p = 23 > 3, Euler's relation puts the cubic itself in the
ideal of its partials, so the partials suffice.  Prints JSON."""
import json
import sys

import sympy as sp

from a5 import ORBIT_O

P = 23
Xs = sp.symbols("X0:5")
X = list(Xs) + [-sum(Xs)]


def smooth(theta):
    G = sum(c**3 for c in X) + theta * sum(X[i] * X[j] * X[k] for (i, j, k) in ORBIT_O)
    parts = [sp.Poly(sp.diff(G, v), *Xs, modulus=P) for v in Xs]
    gb = sp.groebner([q.as_expr() for q in parts], *Xs, modulus=P, order="grevlex")
    pure = {v: False for v in Xs}
    for g in gb.exprs:
        lm = sp.Poly(g, *Xs, modulus=P).monoms(order="grevlex")[0]
        nz = [i for i, e in enumerate(lm) if e]
        if len(nz) == 1:
            pure[Xs[nz[0]]] = True
    return all(pure.values()), len(gb.exprs)


out = {}
for s in (3, -3, 9, -9):
    th = (6 * pow((s - 1) % P, -1, P)) % P
    ok, n = smooth(th)
    out["s=%d" % (s % P)] = {"theta": th, "smooth": ok, "groebner_size": n}
print(json.dumps(out, indent=1, sort_keys=True))
sys.exit(0 if all(v["smooth"] for v in out.values()) else 1)
