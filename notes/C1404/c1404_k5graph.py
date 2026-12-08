#!/usr/bin/env python3
"""C1404: the graph on the 130 binary states of order 26 whose edges are the |Gram| = 14 (k = 5)
pairs, i.e. the pairs joined by fully degenerate ("junction") arcs.  Reads c1404_binary_p5.json.
Prints component sizes, regularity and the exact integer Laplacian characteristic data.

Usage: python3 c1404_k5graph.py [--out FILE]
"""
import json, sys, argparse
from collections import Counter
import numpy as np
import sympy as sp

ap = argparse.ArgumentParser(); ap.add_argument("--out"); a = ap.parse_args()
d = json.load(open("c1404_binary_p5.json"))
F = np.ones((d["count"], 26), dtype=np.int64)
for i, N in enumerate(d["negative_sets"]):
    F[i, 1 + np.array(N)] = -1
G = F @ F.T
out = {"bundle": "c1404_k5graph", "schema_version": 1}
for g in (14, 10, 6):
    A = (np.abs(G) == g).astype(int); np.fill_diagonal(A, 0)
    seen = set(); comps = []
    for i in range(len(A)):
        if i in seen: continue
        o = {i}; st = [i]
        while st:
            for k in np.nonzero(A[st.pop()])[0]:
                if int(k) not in o: o.add(int(k)); st.append(int(k))
        seen |= o; comps.append(len(o))
    deg = sorted(set(A.sum(1).tolist()))
    L = sp.Matrix((np.diag(A.sum(1)) - A).tolist())
    x = sp.symbols("x")
    fac = sp.factor_list(L.charpoly(x).as_expr())[1]
    out[f"absgram_{g}"] = {"degrees": deg, "component_sizes": sorted(comps),
                           "laplacian_charpoly_factors": sorted([[str(f), int(m)] for f, m in fac])}
txt = json.dumps(out, indent=1, sort_keys=True) + "\n"
if a.out: open(a.out, "w").write(txt)
for k, v in out.items():
    if isinstance(v, dict): print(k, v["degrees"], v["component_sizes"], v["laplacian_charpoly_factors"])
