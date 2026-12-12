"""C1447: structure of the excess Z_TI / Z_emb of the binary form-carry complex of W(5, 2).

For f in Z_TI the function G_L(t) = f(t, z) + f(t, x0) + f(t, y0) on L^perp is linear on each of the
three TI planes through L; its failure to be linear on L^perp is one bit
o_L(f) = G_L(u) + G_L(w) + G_L(u + w)  (u, w in two different planes through L).
o: Z_TI -> F_2^{TI lines} has kernel Z_emb.  This script reports dim of the image O and compares it
with natural line-function spaces: the point-line incidence image, and the span of the
anisotropy indicators of the 64 quadratic forms polarizing to omega.

Replay: uv run --no-project --with python-flint==0.9.0 --with numpy python -I ti_excess_q2.py
"""
from __future__ import annotations

import json
import os
import sys

import flint
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from formcarry_h1 import build, equations, rank_mod_p  # noqa: E402

p = 2
F, G, omega, pts, pid, pairs, n, var, tlines = build(2)
rows, frames = equations(2, G, omega, pts, var, tlines, "ti")
A = flint.nmod_mat(len(rows), n, [0] * (len(rows) * n), 2)
for i, r in enumerate(rows):
    for k, v in r.items():
        A[i, k] = v
X, nul = A.nullspace()
Z = np.array([[int(X[i, j]) for i in range(n)] for j in range(nul)], dtype=np.int64)


def fval(f, x, y):
    vv = var(x, y)
    return 0 if vv is None else int(f[vv[0]])


def add(x, y):
    return tuple((a + b) % 2 for a, b in zip(x, y))


O = np.zeros((nul, len(tlines)), dtype=np.uint8)
for li_i, li in enumerate(tlines):
    x0, y0, thirds, _, _ = G.lines[li]
    z = thirds[0][1]
    basis, _ = frames[li]
    u, w = basis[2], basis[3]
    uw = add(u, w)
    for j in range(nul):
        f = Z[j]
        g = 0
        for t in (u, w, uw):
            g ^= fval(f, t, z) ^ fval(f, t, x0) ^ fval(f, t, y0)
        O[j, li_i] = g
dimO = rank_mod_p(O.copy(), 2)

# point-line incidence image
Inc = np.zeros((len(pts), len(tlines)), dtype=np.uint8)
for li_i, li in enumerate(tlines):
    x0, y0, thirds, _, _ = G.lines[li]
    for v in (x0, y0, thirds[0][1]):
        Inc[pid[v], li_i] = 1
dimInc = rank_mod_p(Inc.copy(), 2)
dimOInc = rank_mod_p(np.concatenate([O, Inc]), 2)


# quadratic forms Q_l = Q0 + l (64 of them), Q0(x) = sum x_i x_{i+3}; line function:
# a_L(Q) = 1 iff Q restricted to L^perp/L is anisotropic (needs Q|_L = 0, i.e. L singular for Q)
def Q(l, x):
    return (sum(x[i] * x[i + 3] for i in range(3)) + sum(a * b for a, b in zip(l, x))) % 2


QF = []
QS = []  # indicator of "L totally singular for Q"
for l in np.ndindex(*(2,) * 6):
    row, srow = [], []
    for li in tlines:
        x0, y0, thirds, _, _ = G.lines[li]
        sing = all(Q(l, v) == 0 for v in (x0, y0, thirds[0][1]))
        basis, _ = frames[li]
        u, w = basis[2], basis[3]
        # Q on L^perp/L well defined only if Q|_L = 0; anisotropic iff Q(u), Q(w), Q(u+w) all 1
        an = sing and all(Q(l, t) == 1 for t in (u, w, add(u, w)))
        row.append(1 if an else 0)
        srow.append(1 if sing else 0)
    QF.append(row)
    QS.append(srow)
QF = np.array(QF, dtype=np.uint8)
QS = np.array(QS, dtype=np.uint8)
out = {
    "dim_Z_TI": nul, "dim_O": dimO, "dim_incidence_image": dimInc, "dim_O_plus_incidence": dimOInc,
    "dim_aniso_span": rank_mod_p(QF.copy(), 2),
    "dim_O_plus_aniso": rank_mod_p(np.concatenate([O, QF]), 2),
    "dim_sing_span": rank_mod_p(QS.copy(), 2),
    "dim_O_plus_sing": rank_mod_p(np.concatenate([O, QS]), 2),
    "O_weights_sample": sorted(set(int(r.sum()) for r in O))[:10],
}
print(json.dumps(out, sort_keys=True))
