"""C1447: identify the second class of the binary form-carry complex of W(5, 2).

Classes in Z_emb (see formcarry_h1.py), as functions f on orthogonal pairs of points of W(5, 2):
  f_ar   the Sp_6(Z/4) Teichmueller form carry, p^{-1} omegahat([x], [y]);
  R      the reviewer's class Q(x)Q(y) + a.d  (x = (a, b), y = (c, d), Q(x) = a.b);
  f_orth the parabolic-quadric class: Q(6, 2) = W(5, 2) by projection from the nucleus; lift each
         point to a singular vector of Qhat = x0x3 + x1x4 + x2x5 + x6^2 over Z/4 and take
         f(x, y) = bhat(Xhat, Yhat) / 2 mod 2, bhat the polar form of Qhat over Z/4.
Reports which classes lie in Z_emb and the ranks of B plus each combination (exact, q = 2).

Replay: uv run --no-project --with python-flint==0.9.0 --with numpy python -I formcarry_q2_classes.py
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from formcarry_h1 import build, csr_apply, equations, rank_mod_p, to_csr  # noqa: E402

q = p = 2
F, G, omega, pts, pid, pairs, n, var, tlines = build(q)


def Qp(x):
    return sum(x[i] * x[i + 3] for i in range(3))


f_ar = np.zeros(n, dtype=np.int64)
R = np.zeros(n, dtype=np.int64)
f_orth = np.zeros(n, dtype=np.int64)

# singular Z/4 lifts of the nucleus-projection preimages
lift = {}
for x in pts:
    s = Qp(x) % 2
    k = Qp(x)  # integer value of Q' on the 0/1 lift
    need = ((k + s) // 2) % 2 if (k + s) % 2 == 0 else None
    assert need is not None
    g = next(gg for gg in np.ndindex(*(2,) * 6) if omega(x, gg) % 2 == need) if need else (0,) * 6
    X = [(x[i] + 2 * g[i]) % 4 for i in range(6)] + [s]
    assert (sum(X[i] * X[i + 3] for i in range(3)) + X[6] * X[6]) % 4 == 0
    lift[x] = X


def bhat(X, Y):
    return (sum(X[i] * Y[i + 3] + X[i + 3] * Y[i] for i in range(3)) + 2 * X[6] * Y[6]) % 4


for (a, b), col in pairs.items():
    x, y = pts[a], pts[b]
    s = sum(x[i] * y[i + 3] - x[i + 3] * y[i] for i in range(3)) % 4
    f_ar[col] = s // 2
    R[col] = (Qp(x) * Qp(y) + sum(x[i] * y[i + 3] for i in range(3))) % 2
    v = bhat(lift[x], lift[y])
    assert v % 2 == 0
    f_orth[col] = v // 2

Bgen = np.zeros((len(pts) * 6, n), dtype=np.uint8)
for (a, b), col in pairs.items():
    x, y = pts[a], pts[b]
    for j in range(6):
        e = tuple(1 if t == j else 0 for t in range(6))
        Bgen[b * 6 + j, col] = omega(x, e)
        Bgen[a * 6 + j, col] = omega(e, y)

rows, _ = equations(q, G, omega, pts, var, tlines, "emb")
csr = to_csr(rows, n)
out = {"q": 2}
for name, v in (("f_ar", f_ar), ("R", R), ("f_orth", f_orth)):
    out[f"{name}_in_Z_emb"] = not csr_apply(csr, v, p).any()


def rk(*vs):
    M = np.concatenate([Bgen] + [np.asarray(v, dtype=np.uint8)[None, :] % 2 for v in vs])
    return rank_mod_p(M, p)


out["dim_B"] = rk()
for label, vs in (("B+f_ar", (f_ar,)), ("B+R", (R,)), ("B+f_orth", (f_orth,)),
                  ("B+f_ar+R", (f_ar, R)), ("B+f_ar+f_orth", (f_ar, f_orth)),
                  ("B+R+f_orth", (R, f_orth)), ("B+f_ar+R+f_orth", (f_ar, R, f_orth))):
    out["rank_" + label] = rk(*vs)
# which combination f_orth = s1 f_ar + s2 R mod B
for s1 in (0, 1):
    for s2 in (0, 1):
        comb = (f_orth + s1 * f_ar + s2 * R) % 2
        if rk(comb) == out["dim_B"]:
            out["f_orth_mod_B"] = f"{s1}*f_ar + {s2}*R"
print(json.dumps(out, sort_keys=True))
