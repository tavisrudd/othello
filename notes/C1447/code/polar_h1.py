"""C1447 stage 2: exterior-check cohomology H^1_ext for polar-space subgeometries of PG(r-1, q).

For a point set P (singular points), line set L (totally singular lines) and plane set (totally
singular planes) of a polar space embedded in PG(V), the word space is E = (+)_{L in lines} Q(L; V/L),
C = delta(heights at points of P), and the exterior checks are those of C1444 restricted to the
polar planes: for each polar plane P and a in ann(P), a.d|_P lies in im(delta_0^P).
H1_ext = dim ker(ext) - dim C.  The full projective space ("pg") is the control (C1444: H1 = 1).

Usage: python polar_h1.py <kind> <q>   kind in {pg5, pg6, sp6, qplus6, q7}
"""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "C1444", "code"))
from collapse_allq import GF, Geo, _dot, apply_rows, delta, fp_rank, kappa  # noqa: E402


def make_form(kind: str, F: GF):
    add, mul, neg = F.add, F.mul, F.neg

    def symp(x, y):  # x0y3 - x3y0 + x1y4 - x4y1 + x2y5 - x5y2
        s = 0
        for i in range(3):
            s = add[s][mul[x[i]][y[i + 3]]]
            s = add[s][neg[mul[x[i + 3]][y[i]]]]
        return s

    def quad(x):  # x0x1 + x2x3 + x4x5 (+ x6^2)
        s = 0
        for i in (0, 2, 4):
            s = add[s][mul[x[i]][x[i + 1]]]
        if len(x) == 7:
            s = add[s][mul[x[6]][x[6]]]
        return s

    def bil(x, y):
        return F.sub[F.sub[quad(tuple(add[a][b] for a, b in zip(x, y)))][quad(x)]][quad(y)]

    if kind in ("pg5", "pg6"):
        return (lambda x: True), (lambda x, y: True)
    if kind == "sp6":
        return (lambda x: True), (lambda x, y: symp(x, y) == 0)
    if kind in ("qplus6", "q7"):
        return (lambda x: quad(x) == 0), (lambda x, y: bil(x, y) == 0)
    raise ValueError(kind)


def run(kind: str, q: int) -> dict:
    r = {"pg5": 5, "pg6": 6, "sp6": 6, "qplus6": 6, "q7": 7}[kind]
    F = GF(q)
    G = Geo(F, r)
    sing, orth = make_form(kind, F)
    pts = [v for v in G.points if sing(v)]
    pset = set(pts)
    tlines = [li for li, (x0, y0, _, _, _) in enumerate(G.lines) if x0 in pset and y0 in pset and orth(x0, y0)
              and all(z in pset for _, z, _ in G.lines[li][2])]
    tpos = {li: i for i, li in enumerate(tlines)}
    blk = (q - 1) * (r - 2)
    n = len(tlines) * blk

    def vec(word):
        out = []
        for li in tlines:
            for x in word[li]:
                out.extend(G.coords(li, x))
        return out

    # coboundary generators
    cg = []
    for x in pts:
        for j in range(r):
            cg.append(vec(delta(G, {x: tuple(1 if i == j else 0 for i in range(r))})))
    dim_c = fp_rank(F, [{j: a for j, a in enumerate(c) if a} for c in cg], n)
    kap = vec(kappa(G))
    dim_ck = fp_rank(F, [{j: a for j, a in enumerate(c) if a} for c in cg + [kap]], n)

    # totally singular planes
    seen = {}
    for li in tlines:
        x0, y0 = G.lines[li][0], G.lines[li][1]
        for z in pts:
            if not (orth(x0, z) and orth(y0, z)):
                continue
            rows, _ = G.rref([list(x0), list(y0), list(z)])
            if len(rows) < 3:
                continue
            key = tuple(tuple(rw) for rw in rows)
            seen.setdefault(key, rows)
    planes = list(seen.values())

    checks: list[dict] = []
    for prow in planes:
        R, piv = G.rref(prow)
        free = [c for c in range(r) if c not in piv]
        ann = []
        for fc in free:
            a = [0] * r
            a[fc] = 1
            for i, pc in enumerate(piv):
                a[pc] = F.neg[R[i][fc]]
            ann.append(a)
        ppts = [v for v in G.points if all(_dot(F, a, v) == 0 for a in ann)]
        assert all(v in pset for v in ppts)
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
                    coef = lam if v == z else (F.neg[1] if v == x0 else (F.neg[c] if v == y0 else 0))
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
                h[pc] = F.neg[R2[i][fc]]
            hs.append(h)
        for a in ann:
            for h in hs:
                row: dict[int, int] = {}
                for li in plines:
                    piv_l = G.lines[li][4]
                    np_l = [i for i in range(r) if i not in piv_l]
                    for ci in range(q - 1):
                        hv = h[lpos[li] * (q - 1) + ci]
                        if not hv:
                            continue
                        base = tpos[li] * blk + ci * (r - 2)
                        for j, i in enumerate(np_l):
                            if a[i]:
                                row[base + j] = F.add[row.get(base + j, 0)][F.mul[hv][a[i]]]
                checks.append({k: v for k, v in row.items() if v})
    for col in cg + [kap]:
        assert not any(apply_rows(F, checks, col)), "C or kappa fails an exterior check"
    rank_ext = fp_rank(F, checks, n)
    extra = {}
    if kind == "sp6":
        # Intrinsic symplectic subcomplex: a lifted line over a TI line L is TI (for some first-order
        # deformation of the form) iff every defect lies in L^perp / L, i.e. omega(x0, d) = omega(y0, d) = 0.
        def symp(x, y):
            s = 0
            for i in range(3):
                s = F.add[s][F.mul[x[i]][y[i + 3]]]
                s = F.add[s][F.neg[F.mul[x[i + 3]][y[i]]]]
            return s
        S = []
        for li in tlines:
            x0, y0 = G.lines[li][0], G.lines[li][1]
            piv_l = G.lines[li][4]
            np_l = [i for i in range(r) if i not in piv_l]
            for ci in range(q - 1):
                base = tpos[li] * blk + ci * (r - 2)
                for u in (x0, y0):
                    row = {}
                    for j, i in enumerate(np_l):
                        e = tuple(1 if t == i else 0 for t in range(r))
                        v = symp(u, e)
                        if v:
                            row[base + j] = v
                    S.append(row)
        rank_S = fp_rank(F, S, n)
        rank_ext_S = fp_rank(F, checks + S, n)
        SC = [apply_rows(F, S, c) for c in cg]
        rank_SC = fp_rank(F, [{j: a for j, a in enumerate(v) if a} for v in SC], len(S))
        dim_c_int = dim_c - rank_SC
        dim_e_int = n - rank_S
        kap_in = not any(apply_rows(F, S, kap))
        SK = apply_rows(F, S, kap)
        rank_SCK = fp_rank(F, [{j: a for j, a in enumerate(v) if a} for v in SC + [SK]], len(S))
        # kappa + C meets E_int  <=>  S.kappa in S.C ; then the arithmetic class lives in the intrinsic complex
        extra_k = {"arith_class_in_E_int": rank_SCK == rank_SC}
        extra = {
            "dim_E_int": dim_e_int,
            "dim_C_int": dim_c_int,
            "dim_ker_ext_int": n - rank_ext_S,
            "H1_ext_int_dim": (n - rank_ext_S) - dim_c_int,
            "kappa_in_E_int": kap_in,
            **extra_k,
        }
    return {**extra,
        "kind": kind, "q": q, "r": r,
        "points": len(pts), "lines": len(tlines), "planes": len(planes),
        "dim_E": n, "dim_Pts": len(pts) * (r - 1), "dim_C": dim_c,
        "dim_ker_delta": len(pts) * (r - 1) - dim_c,
        "kappa_outside_C": dim_ck == dim_c + 1,
        "exterior_checks_rank": rank_ext,
        "H1_ext_dim": n - rank_ext - dim_c,
    }


if __name__ == "__main__":
    print(json.dumps(run(sys.argv[1], int(sys.argv[2])), sort_keys=True))
