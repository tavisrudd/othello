#!/usr/bin/env python3
"""C1404: all binary +l eigenvectors of the Paley conference matrix of order p^2+1, by exact
meet-in-the-middle enumeration (complete search of {s in {+-1}^n : s_0 = +1, C s = l s}).

Method: h(s) = r . ((l I - C) s) mod 2^64 for a fixed pseudo-random integer vector r is linear in
s; split the p^2 field points into two halves, tabulate h on each half, and match
h_A + h_B + h_apex = 0.  Every match is then verified exactly in integer arithmetic, so hash
collisions cannot create false positives; a true solution always matches, so none is missed.
Feasible for p = 3, 5, 7 (p = 7: 2^24 x 2^25 table join, about 1 GB RAM).

Usage: python3 c1404_binary_mitm.py P NR [--out FILE]
"""
from __future__ import annotations
import argparse, json, sys
from collections import Counter
import numpy as np
from c1404_lib import paley, apex_stabilizer


def table(c):
    h = np.zeros(1, dtype=np.uint64)
    for cj in c:                       # bit j of the index = 1  <=>  s_j = -1
        h = np.concatenate([h + cj, h - cj])
    return h


def solve(p, nr):
    C = paley(p, nr); n = len(C); q = n - 1
    A = p * np.eye(n, dtype=np.int64) - C
    rng = np.random.default_rng(12345)
    r = rng.integers(-2**40, 2**40, size=n, dtype=np.int64)
    c = (r @ A).astype(np.int64).view(np.uint64)
    na = q // 2
    with np.errstate(over="ignore"):
        hA = table(c[1:1 + na]); hB = table(c[1 + na:])
        order = np.argsort(hA, kind="stable"); hAs = hA[order]
        target = (np.uint64(0) - hB - c[0])
        lo = np.searchsorted(hAs, target, side="left"); hi = np.searchsorted(hAs, target, side="right")
    sols = []
    for ib in np.nonzero(hi > lo)[0]:
        for ia in order[lo[ib]:hi[ib]]:
            s = np.ones(n, dtype=np.int64)
            for j in range(na):
                if (int(ia) >> j) & 1: s[1 + j] = -1
            for j in range(q - na):
                if (int(ib) >> j) & 1: s[1 + na + j] = -1
            if (A @ s == 0).all():
                sols.append(s)
    sols.sort(key=lambda s: tuple(-s))
    return C, np.array(sols)


def analyse(p, nr, C, F):
    n = len(C); q = n - 1
    out = {"bundle": "c1404_binary_mitm", "schema_version": 1, "p": p, "nr": nr, "order": n,
           "search_domain": f"all 2^{q} sign vectors with apex +1", "count": len(F),
           "negative_set_sizes": sorted(set(int((f == -1).sum()) for f in F)),
           "span_rank": int(np.linalg.matrix_rank(F)) if len(F) else 0,
           "negative_sets": [[int(j) for j in np.nonzero(f[1:] == -1)[0]] for f in F]}
    key = {tuple(f.tolist()): i for i, f in enumerate(F)}
    perms = apex_stabilizer(p, nr); seen = set(); sizes = []
    for i in range(len(F)):
        if i in seen: continue
        o = set()
        for pm in perms:
            g = np.ones(n, dtype=np.int64); g[1 + np.array(pm)] = F[i, 1:]; o.add(key[tuple(g.tolist())])
        seen |= o; sizes.append(len(o))
    out["orbit_sizes_under_apex_stabilizer"] = sorted(sizes)
    out["apex_stabilizer_order"] = len(perms)
    G = F @ F.T
    out["gram_offdiagonal_counts"] = {str(k): v for k, v in sorted(Counter(G[np.triu_indices(len(F), 1)].tolist()).items())}
    Cf = C.astype(float); s = F[0].astype(float); rays = Counter()
    for j in range(1, len(F)):
        t = F[j].astype(float); S = np.nonzero(s * t == 1)[0]; T = np.nonzero(s * t == -1)[0]
        Ch = s[:, None] * Cf * s[None, :]
        rays[(abs(int(G[0, j])), int(np.linalg.matrix_rank(Ch[np.ix_(S, T)])))] += 1
    out["rays_at_first_state_absgram_k_count"] = [[g, k, v] for (g, k), v in sorted(rays.items())]
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("p", type=int); ap.add_argument("nr", type=int); ap.add_argument("--out")
    a = ap.parse_args()
    C, F = solve(a.p, a.nr)
    res = analyse(a.p, a.nr, C, F)
    if a.out:
        open(a.out, "w").write(json.dumps(res, sort_keys=True, separators=(",", ":")) + "\n")
    print({k: v for k, v in res.items() if k not in ("negative_sets",)})
    return 0


if __name__ == "__main__":
    sys.exit(main())
