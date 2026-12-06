#!/usr/bin/env python3
"""C1376 (d): the marking symmetry s -> -s and the row relation, checked at p = 23.

    python3 -s symmetry.py DETECTOR_DIR > symmetry.json

Reuses read-only the evaluator papers/sym5-griffiths-density/verification/detector-23.

Part 1 (marking swap).  gamma = the coordinate permutation q -> 2q of P^1(F_5), an element of
PGL_2(F_5) outside PSL_2(F_5).  Checks, over F_23, for (s,-s) in {(3,-3),(9,-9)}:
  * gamma is an odd permutation of the six labels and has determinant -1 on W in the basis
    e_i - e_5 (also over Z);
  * gamma maps every F_23-rational line of V_s to a line of V_{-s};
  * the sign eps in  f^{(-s)}_{gamma(i) gamma(j)} (gamma L) = eps * f^{(s)}_{ij}(L)  for every
    rational line L and several (i,j); reports the set of eps consistent with ALL evaluations.
The report proves cl(Z_{-s}) = -eps * cl(Z_s); eps = -1 gives equality.

Part 2 (row relation).  The raw row r in F_7^5 determines b in F_7^300 linearly.  Theorem
3.2(3)/Step 5 of the Selmer paper says 4b = m(l_S) lies in the image of m: L -> F_7^300.
Computes the subspace {r : 4 b(r) in im m} for p = 2, 4, 6 mod 7 and its annihilator.
"""
import json
import sys

sys.path.insert(0, sys.argv[1])

import numpy as np  # noqa: E402

import run as R  # noqa: E402
from a5 import A5, IDENT, inverse  # noqa: E402
from detector_la import ELL, DetectorSystem, nullspace_mod  # noqa: E402
from geometry import P, Degenerate, EdgeEvaluator, Marking, act, cubic_K  # noqa: E402

LABEL_POINTS = ("inf", 0, 1, 4, 2, 3)
POINT_LABEL = {pt: i for i, pt in enumerate(LABEL_POINTS)}
GAMMA = tuple(POINT_LABEL[q if q == "inf" else (2 * q) % 5] for q in LABEL_POINTS)


def perm_sign(g):
    sgn, seen = 1, set()
    for i in range(len(g)):
        if i in seen:
            continue
        n, j = 0, i
        while j not in seen:
            seen.add(j)
            j = g[j]
            n += 1
        if n % 2 == 0:
            sgn = -sgn
    return sgn


def W_det(g):
    """det of g on W in the basis e_i - e_5: g(e_i - e_5) = e_{g i} - e_{g 5}."""
    M = np.zeros((5, 5), dtype=np.int64)
    for i in range(5):
        for lab, c in ((g[i], 1), (g[5], -1)):
            if lab != 5:
                M[lab, i] += c
    return int(round(np.linalg.det(M)))


def part1():
    out = {"gamma_oneline": "".join(map(str, GAMMA)), "gamma_in_A5": GAMMA in A5,
           "gamma_sign_on_labels": perm_sign(GAMMA), "gamma_det_on_W": W_det(GAMMA), "pairs": {}}
    edges = [(4, 5), (2, 3), (0, 5), (1, 3)]
    for s in (3, 9):
        mk, mkm = Marking(s), Marking(-s)
        K, keys, lines, _ = R.fixed_lines(mk, IDENT)
        ev, evm = EdgeEvaluator(K, mk), EdgeEvaluator(K, mkm)
        on_target = 0
        cnt = {1: 0, -1: 0}
        trivial = evaluated = 0
        for L in lines:
            gL = (act(GAMMA, L[0]), act(GAMMA, L[1]))
            ok = all(cubic_K(K, mkm.theta, [K.add(K.smul(c1, a), K.smul(c2, b))
                                             for a, b in zip(*gL)]) == K.zero
                     for (c1, c2) in ((1, 0), (0, 1), (1, 1), (1, 2)))
            on_target += ok
            for (i, j) in edges:
                try:
                    a = ev.fij(i, j, L)
                    b = evm.fij(GAMMA[i], GAMMA[j], gL)
                except Degenerate:
                    continue
                evaluated += 1
                if a is None and b is None:
                    trivial += 1
                    continue
                if a == b:
                    cnt[1] += 1
                if ev.R.neg(a) == b:
                    cnt[-1] += 1
        nontriv = evaluated - trivial
        out["pairs"]["s=%d" % s] = {
            "rational_lines": len(lines), "gamma_images_on_V_minus_s": on_target,
            "evaluations": evaluated, "both_zero": trivial,
            "match_eps_plus": cnt[1], "match_eps_minus": cnt[-1],
            "eps": [e for e in (1, -1) if cnt[e] == nontriv],
        }
    return out


def part2():
    out = {}
    for p in (23, 53, 13):
        ds = DetectorSystem(p)
        keys = sorted(ds.m.keys())
        Mm = [list(map(int, ds.m[k])) for k in keys]            # 300 x dimL
        cols = []
        conflicts = 0
        for k in range(5):
            r = [1 if j == k else 0 for j in range(5)]
            allg, c = R.logsig_all(R.shape_logs(r))
            conflicts += c
            b = ds.b_vector(allg)
            cols.append([(4 * b[key]) % ELL for key in keys])
        # solve 4 b(r) = m(l): kernel of [B | -M] projected to r
        A = [[cols[k][row] for k in range(5)] + [(-v) % ELL for v in Mm[row]] for row in range(300)]
        ns = nullspace_mod(A, 5 + ds.dimL)
        rs = [v[:5] for v in ns]
        # annihilator of the r-projection
        ann = nullspace_mod(rs, 5) if rs else None
        rank_b = 5 - len(nullspace_mod([[cols[k][row] for k in range(5)] for row in range(300)], 5))
        out["p=%d (mod 7: %d)" % (p, p % 7)] = {
            "dim_L": ds.dimL, "rank_m": ds.m_rank(), "rank_r_to_b": rank_b,
            "shape_conjugation_conflicts": conflicts,
            "dim_admissible_r": 5 - len(ann), "relations_on_r": ann,
        }
    return out


print(json.dumps({"p": P, "marking_swap": part1(), "row_relation": part2()}, indent=1, sort_keys=True))
