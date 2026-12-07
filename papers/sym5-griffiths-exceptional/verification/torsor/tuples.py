#!/usr/bin/env python3
"""tuples.py: computed check of the monodromy lemma: the linear part of the mod-7
monodromy of the torsor is all of SL_2(F_7).

Enumerates every tuple (u, u', -1, h) in SL_2(F_7) with u, u' nontrivial
unipotent (trace 2, u != 1), h of trace 1 (order 6), and u u' (-1) h = 1 or
u' u (-1) h = 1 (both orders; -1 is central), and checks that each tuple
generates SL_2(F_7) (order 336).  Also counts, for the record, how many pairs
(u, u') share their fixed line.  Standard library only; deterministic output.
The lemma is proved by hand; this is an independent computed check.
"""
import json
from itertools import product

P = 7
def mul(a, b):
    return ((a[0]*b[0] + a[1]*b[2]) % P, (a[0]*b[1] + a[1]*b[3]) % P,
            (a[2]*b[0] + a[3]*b[2]) % P, (a[2]*b[1] + a[3]*b[3]) % P)
I = (1, 0, 0, 1); M1 = (P - 1, 0, 0, P - 1)
SL = [g for g in product(range(P), repeat=4) if (g[0]*g[3] - g[1]*g[2]) % P == 1]
assert len(SL) == 336
inv = {g: next(h for h in SL if mul(g, h) == I) for g in SL}
tr = lambda g: (g[0] + g[3]) % P
unip = [g for g in SL if tr(g) == 2 and g != I]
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
def fixed_line(u):
    # kernel of u - 1 (a line), normalised
    for v in ((1, 0),) + tuple((x, 1) for x in range(P)):
        w = ((u[0]*v[0] + u[1]*v[1]) % P, (u[2]*v[0] + u[3]*v[1]) % P)
        if w == v: return v
tuples = 0; same_line = 0; bad = 0
for u, up in product(unip, unip):
    for order in (0, 1):
        prod = mul(mul(u, up) if order == 0 else mul(up, u), M1)
        h = inv[prod]
        if tr(h) != 1: continue
        tuples += 1
        if fixed_line(u) == fixed_line(up): same_line += 1
        if gen_order([u, up, M1, h]) != 336: bad += 1
print(json.dumps({"unipotents": len(unip), "valid_tuples": tuples,
                  "valid_tuples_same_fixed_line": same_line,
                  "tuples_not_generating_SL2F7": bad}, sort_keys=True))
