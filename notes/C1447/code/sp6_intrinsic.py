"""C1447: H^1_ext of the intrinsic first-order thickening complex of the symplectic polar space W(5, q).

Words: for each totally isotropic (TI) line L and c in F_q^x, a defect in L^perp/L (the intrinsic
condition for lifted lines to stay TI, see polar_h1.py). Coboundaries: C_int = delta(Pts) cap E_int.
Exterior checks: for each TI plane P and a in ann(P), a.d|_P in im(delta_0^P).

Certificate: an exact upper bound rank(H) <= n - dim(C_int + F_q*arith) (H annihilates them, checked
exactly) and a lower bound rank(R H) for a seeded random projection R.  Equality certifies
H^1_ext,int = 1, spanned by the arithmetic (W_2) class.

Usage: python sp6_intrinsic.py <q> [seed]
"""
from __future__ import annotations

import json
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "C1444", "code"))
import flint  # noqa: E402
from collapse_allq import GF, Geo, _dot, delta, kappa  # noqa: E402

q = int(sys.argv[1])
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 1
F = GF(q)
assert F.k == 1, "prime q only (numpy mod-p projection)"
r = 6
G = Geo(F, r)


def symp(x, y):
    s = 0
    for i in range(3):
        s = (s + x[i] * y[i + 3] - x[i + 3] * y[i]) % q
    return s


pts = list(G.points)
tlines = [li for li, (x0, y0, _, _, _) in enumerate(G.lines) if symp(x0, y0) == 0]
tpos = {li: i for i, li in enumerate(tlines)}
blk = (q - 1) * (r - 2)

# E_int basis per TI line: two vectors spanning L^perp / L
binfo = {}
for li in tlines:
    x0, y0 = G.lines[li][0], G.lines[li][1]
    perp = [v for v in pts if symp(x0, v) == 0 and symp(y0, v) == 0]
    rows, _ = G.rref([list(x0), list(y0)])
    basis = []
    for v in perp:
        R2, _ = G.rref(rows + [list(b) for b in basis] + [list(v)])
        if len(R2) == 2 + len(basis) + 1:
            basis.append(v)
            if len(basis) == 2:
                break
    bc = [G.coords(li, b) for b in basis]  # 4 coords each
    # pick two coordinate positions where the 2x2 minor is invertible (to read E_int coords back)
    for i in range(4):
        for j in range(i + 1, 4):
            det = (bc[0][i] * bc[1][j] - bc[0][j] * bc[1][i]) % q
            if det:
                binfo[li] = (bc, (i, j), det)
                break
        if li in binfo:
            break
nint = len(tlines) * (q - 1) * 2


def to_int(vec_full):
    """E coords (4 per block) -> E_int coords (2 per block); asserts membership."""
    out = [0] * nint
    for li in tlines:
        bc, (i, j), det = binfo[li]
        idet = pow(det, q - 2, q)
        for ci in range(q - 1):
            base = tpos[li] * blk + ci * (r - 2)
            v = vec_full[base:base + 4]
            # solve a*b0 + b*b1 = v on positions i, j
            a = (v[i] * bc[1][j] - v[j] * bc[1][i]) * idet % q
            b = (bc[0][i] * v[j] - bc[0][j] * v[i]) * idet % q
            assert all((a * bc[0][t] + b * bc[1][t] - v[t]) % q == 0 for t in range(4)), "not in E_int"
            k = (tpos[li] * (q - 1) + ci) * 2
            out[k], out[k + 1] = a, b
    return out


def vec(word):
    out = []
    for li in tlines:
        for x in word[li]:
            out.extend(G.coords(li, x))
    return out


def outside(vec_full):
    """omega(x0, d), omega(y0, d) per block: zero iff the word lies in E_int."""
    out = []
    for li in tlines:
        x0, y0 = G.lines[li][0], G.lines[li][1]
        piv = G.lines[li][4]
        npv = [i for i in range(r) if i not in piv]
        for ci in range(q - 1):
            base = tpos[li] * blk + ci * (r - 2)
            d = [0] * r
            for j, i in enumerate(npv):
                d[i] = vec_full[base + j]
            out += [symp(x0, d), symp(y0, d)]
    return out


# coboundaries and the arithmetic class
cg = [vec(delta(G, {x: tuple(1 if i == j else 0 for i in range(r))})) for x in pts for j in range(r)]
kap = vec(kappa(G))
nS = len(tlines) * (q - 1) * 2
A = flint.nmod_mat(nS, len(cg) + 1, q)
for jc, c in enumerate(cg + [kap]):
    for i, a in enumerate(outside(c)):
        if a:
            A[i, jc] = a
# nullspace of A: combinations sum x_j cg_j + x_k kappa lying in E_int
X, nullity = A.nullspace()
combos = [[int(X[i, j]) for i in range(len(cg) + 1)] for j in range(nullity)]
n_full = len(tlines) * blk


CG = np.array(cg + [kap], dtype=np.int64)  # (ncg+1) x n_full
del cg
CO = np.array(combos, dtype=np.int64).reshape(len(combos), CG.shape[0])
COMB = (CO @ CG) % q
del CG
cint_vecs, arith_vec = [], None
for idx, co in enumerate(combos):
    if co[-1]:
        inv = pow(co[-1], q - 2, q)
        arith_vec = [(a * inv) % q for a in to_int(COMB[idx].tolist())]
        break
for idx, co in enumerate(combos):
    v = to_int(COMB[idx].tolist())
    if co[-1]:
        v = [(a - co[-1] * b) % q for a, b in zip(v, arith_vec)]
    cint_vecs.append(v)
del COMB


def rank_rows(rows, ncols):
    if not rows:
        return 0
    M = flint.nmod_mat(len(rows), ncols, [x for rw in rows for x in rw], q)
    return M.rank()


dim_cint = rank_rows(cint_vecs, nint)
dim_cint_arith = rank_rows(cint_vecs + [arith_vec], nint) if arith_vec else dim_cint

# exterior checks in E_int coordinates (sparse rows)
seen = {}
for li in tlines:
    x0, y0 = G.lines[li][0], G.lines[li][1]
    for z in pts:
        if symp(x0, z) or symp(y0, z):
            continue
        rows, _ = G.rref([list(x0), list(y0), list(z)])
        if len(rows) == 3:
            seen.setdefault(tuple(tuple(rw) for rw in rows), rows)
planes = list(seen.values())
checks = []
for prow in planes:
    R, piv = G.rref(prow)
    free = [c for c in range(r) if c not in piv]
    ann = []
    for fc in free:
        a = [0] * r
        a[fc] = 1
        for i, pc in enumerate(piv):
            a[pc] = (-R[i][fc]) % q
        ann.append(a)
    ppts = [v for v in pts if all(_dot(F, a, v) == 0 for a in ann)]
    pk = set(ppts)
    plines = [li for li in tlines if G.lines[li][0] in pk and G.lines[li][1] in pk]
    lpos = {li: i for i, li in enumerate(plines)}
    nloc = len(plines) * (q - 1)
    gen = []
    for v in ppts:
        row = [0] * nloc
        for li in G.lines_through[G.pidx[v]]:
            if li not in lpos:
                continue
            x0, y0, thirds, _, _ = G.lines[li]
            for ci, (c, z, lam) in enumerate(thirds):
                coef = lam if v == z else (q - 1 if v == x0 else ((-c) % q if v == y0 else 0))
                if coef:
                    row[lpos[li] * (q - 1) + ci] = coef
        gen.append(row)
    R2, piv2 = G.rref(gen)
    free2 = [c for c in range(nloc) if c not in piv2]
    hs = []
    for fc in free2:
        h = [0] * nloc
        h[fc] = 1
        for i, pc in enumerate(piv2):
            h[pc] = (-R2[i][fc]) % q
        hs.append(h)
    for a in ann:
        # a evaluated on the E_int basis vectors of each line (a vanishes on L)
        av = {li: [sum(a[t] * b[t] for t in range(r)) % q for b in
                   [G.from_coords(li, bc) for bc in binfo[li][0]]] for li in plines}
        for h in hs:
            row = {}
            for li in plines:
                for ci in range(q - 1):
                    hv = h[lpos[li] * (q - 1) + ci]
                    if not hv:
                        continue
                    k = (tpos[li] * (q - 1) + ci) * 2
                    for t in range(2):
                        if av[li][t]:
                            row[k + t] = (row.get(k + t, 0) + hv * av[li][t]) % q
            row = {k: v for k, v in row.items() if v}
            if row:
                checks.append(row)

# exact: checks annihilate C_int and the arithmetic class
VV = np.array(cint_vecs + ([arith_vec] if arith_vec else []), dtype=np.int64).T  # nint x k
for row in checks:
    cols = np.fromiter(row.keys(), dtype=np.int64)
    vals = np.fromiter(row.values(), dtype=np.int64)
    assert not ((vals @ VV[cols]) % q).any(), "check fails on C_int/arith"
del VV

target = nint - dim_cint_arith
m = target + 40
rng = np.random.default_rng(SEED * 1000 + q)
S = np.zeros((m, nint), dtype=np.int32)
for row in checks:
    rcoef = rng.integers(0, q, size=m, dtype=np.int32)
    cols = np.fromiter(row.keys(), dtype=np.int64)
    vals = np.fromiter(row.values(), dtype=np.int32)
    S[:, cols] = (S[:, cols] + np.outer(rcoef, vals)) % q
M = flint.nmod_mat(m, nint, q)
for i in range(m):
    rw = S[i]
    for j in np.nonzero(rw)[0].tolist():
        M[i, j] = int(rw[j])
del S
rank_proj = M.rank()
print(json.dumps({
    "q": q, "seed": SEED, "points": len(pts), "ti_lines": len(tlines), "ti_planes": len(planes),
    "dim_E_int": nint, "dim_C_int": dim_cint, "arith_class_in_E_int": arith_vec is not None,
    "arith_outside_C_int": dim_cint_arith == dim_cint + 1, "exterior_check_rows": len(checks),
    "checks_annihilate_C_int_and_arith": True, "upper_bound_rank": target,
    "projected_rank_lower_bound": rank_proj,
    "H1_ext_int_upper_bound": nint - rank_proj - dim_cint,
}, sort_keys=True))
