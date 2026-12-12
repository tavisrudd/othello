"""C1447: H^1 of the form-carry thickening complex of the symplectic polar space W(5, q), q prime.

Model (report 2026-12-12-c1447-formcarry-report.md).  Choose section lifts xhat of the points of
W(5, q) into W_2(F_q)^6 and fix the standard alternating form omegahat over W_2.  For collinear
(= orthogonal) distinct points x, y put f(x, y) = p^{-1} omegahat(xhat, yhat) in F_q (antisymmetric).
For a totally isotropic (TI) line L = <x0, y0> with third points lam z = x0 + c y0 and word
d_{L,c} = p^{-1}(lamhat zhat - xhat0 - chat yhat0) mod L, R-bilinearity of omegahat gives, for every
x in L^perp:

    G_{L,c}(x) := lam f(x, z) - f(x, x0) - c f(x, y0) = omega(x, d_{L,c})      (f(x, x) = 0).

Since omega(., D) identifies V/L with the dual of L^perp, d is determined by f, and the cocycles are

    Z_emb = { f : x -> G_{L,c}(x) is linear on L^perp, for all TI lines L and c },
    Z_TI  = { f : x -> G_{L,c}(x) is linear on each TI plane P containing L }   (polar-intrinsic).

Coboundaries (change of section h: points -> V): Phi_h(x, y) = omega(x, h(y)) + omega(h(x), y).
Arithmetic class: f_ar(x, y) = p^{-1} omegahat([x], [y]) with Teichmueller lifts [a] = a^p mod p^2.
H^1_* = dim Z_* - dim B.  Validation: f_ar in Z_emb, f_ar not in B, the d derived from f_ar is
-kappa (C1444 carry word, opposite sign convention), and the d derived from Phi_h is delta(h).

Certificates.  q = 2: exact ranks.  Otherwise: exact upper bound rank(A) <= n - dim(B + F f_ar)
(A annihilates B and f_ar, checked exactly) and a lower bound rank(S A) for a seeded sparse random
row projection S; equality certifies H^1 = 1.

Linear algebra: dense F_p rank by blocked elimination in numpy (BLAS float32 matmuls, exact for
these block sizes), cross-checked against python-flint nmod_mat (LGPL) on random matrices and on
the q = 2 instance; Ergodis exposes no general F_q rank kernel (C1444 precedent).

Usage: python formcarry_h1.py <q> [seed] [--variant ti|emb|both]
Replay: uv run --no-project --with python-flint==0.9.0 --with numpy python formcarry_h1.py 2
"""
from __future__ import annotations

import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "C1444", "code"))
from collapse_allq import GF, Geo, delta, kappa  # noqa: E402

T0 = time.time()


def log(msg: str) -> None:
    print(f"[{time.time() - T0:7.1f}s] {msg}", file=sys.stderr, flush=True)


# ----------------------------------------------------------------- dense F_p rank (numpy)

def _inv_mod(M: np.ndarray, p: int) -> np.ndarray:
    k = M.shape[0]
    A = np.concatenate([M.astype(np.int64) % p, np.eye(k, dtype=np.int64)], axis=1)
    for c in range(k):
        piv = c + int(np.nonzero(A[c:, c] % p)[0][0])
        if piv != c:
            A[[c, piv]] = A[[piv, c]]
        A[c] = (A[c] * pow(int(A[c, c]), p - 2, p)) % p
        nz = np.nonzero(A[:, c])[0]
        nz = nz[nz != c]
        if len(nz):
            A[nz] = (A[nz] - np.outer(A[nz, c], A[c])) % p
    return A[:, k:]


def rank_mod_p(A: np.ndarray, p: int, kb: int = 256, chunk: int = 4096) -> int:
    """Rank over F_p of a uint8 matrix (destroyed).  Blocked right-looking elimination."""
    assert kb * (p - 1) ** 2 < 2 ** 24
    R, N = A.shape
    r = 0
    for j0 in range(0, N, kb):
        if r == R:
            break
        j1 = min(N, j0 + kb)
        W = A[r:, j0:j1].astype(np.int64)
        m = W.shape[0]
        used = np.zeros(m, dtype=bool)
        prows, pcols = [], []
        for c in range(j1 - j0):
            cand = np.nonzero((W[:, c] != 0) & ~used)[0]
            if len(cand) == 0:
                continue
            i = int(cand[0])
            used[i] = True
            prows.append(i)
            pcols.append(c)
            rowi = (W[i, c:] * pow(int(W[i, c]), p - 2, p)) % p
            idx = cand[1:]
            if len(idx):
                W[idx, c:] = (W[idx, c:] - np.outer(W[idx, c], rowi)) % p
        k = len(prows)
        if k == 0:
            continue
        others = np.nonzero(~used)[0]
        prows_a = np.array(prows)
        pcols_a = np.array(pcols) + j0
        if len(others):
            Pinv = _inv_mod(A[r + prows_a][:, pcols_a], p)
            Pr = A[r + prows_a, j1:].astype(np.float32)
            for s in range(0, len(others), chunk):
                oc = r + others[s:s + chunk]
                Xc = A[oc][:, pcols_a].astype(np.int64)
                C = ((Xc @ Pinv) % p).astype(np.float32)
                if j1 < N:
                    upd = A[oc, j1:].astype(np.float32) - C @ Pr
                    A[oc, j1:] = np.remainder(upd, p).astype(np.uint8)
                A[oc, j0:j1] = 0
        # move pivot rows to the front of the active block
        front_nonpiv = [i for i in range(k) if not used[i]]
        back_piv = [i for i in prows if i >= k]
        for a, b in zip(front_nonpiv, back_piv):
            A[[r + a, r + b]] = A[[r + b, r + a]]
        r += k
    return r


def flint_rank(rows: np.ndarray, p: int) -> int:
    import flint
    if rows.shape[0] == 0:
        return 0
    return flint.nmod_mat(rows.shape[0], rows.shape[1], [int(x) for x in rows.ravel()], p).rank()


# ----------------------------------------------------------------- geometry and complex

def build(q: int):
    F = GF(q)
    assert F.k == 1, "prime q only"
    p = q
    G = Geo(F, 6)

    def omega(x, y):
        s = 0
        for i in range(3):
            s += x[i] * y[i + 3] - x[i + 3] * y[i]
        return s % p

    pts = list(G.points)
    pid = {v: i for i, v in enumerate(pts)}
    # unordered collinear pairs a < b (indices), variable f(pts[a], pts[b])
    pairs = {}
    for a, x in enumerate(pts):
        for b in range(a + 1, len(pts)):
            if omega(x, pts[b]) == 0:
                pairs[(a, b)] = len(pairs)
    n = len(pairs)

    def var(x, y):
        """(column, sign) of f(x, y); None if x == y."""
        a, b = pid[x], pid[y]
        if a == b:
            return None
        return (pairs[(a, b)], 1) if a < b else (pairs[(b, a)], p - 1)

    tlines = [li for li, (x0, y0, _, _, _) in enumerate(G.lines) if omega(x0, y0) == 0]
    log(f"q={q}: points={len(pts)} pairs={n} TI lines={len(tlines)}")
    return F, G, omega, pts, pid, pairs, n, var, tlines


def line_frame(G, omega, pts, li, p):
    """Basis (x0, y0, u, w) of L^perp and coordinates of every point of L^perp in it."""
    x0, y0 = G.lines[li][0], G.lines[li][1]
    perp = [v for v in pts if omega(x0, v) == 0 and omega(y0, v) == 0]
    basis = [x0, y0]
    for v in perp:
        rows, _ = G.rref([list(b) for b in basis] + [list(v)])
        if len(rows) == len(basis) + 1:
            basis.append(v)
            if len(basis) == 4:
                break
    coords = {}
    for a in np.ndindex(*(p,) * 4):
        if not any(a):
            continue
        v = tuple(sum(a[i] * basis[i][t] for i in range(4)) % p for t in range(6))
        rep, s = G.norm(v)
        if rep not in coords:
            si = pow(s, p - 2, p)
            coords[rep] = tuple(ai * si % p for ai in a)
    assert len(coords) == len(perp)
    return basis, coords


def equations(q, G, omega, pts, var, tlines, variant):
    """Sparse rows (dict col -> coef) of the cocycle conditions.  variant in {'ti', 'emb'}."""
    p = q
    rows = []
    frames = {}
    for li in tlines:
        x0, y0, thirds, _, _ = G.lines[li]
        basis, coords = line_frame(G, omega, pts, li, p)
        frames[li] = (basis, coords)
        u, w = basis[2], basis[3]
        for (c, z, lam) in thirds:
            def Gx(x, coef, row):
                for (yy, cf) in ((z, lam), (x0, p - 1), (y0, (-c) % p)):
                    vv = var(x, yy)
                    if vv is None:
                        continue
                    col, sg = vv
                    row[col] = (row.get(col, 0) + coef * cf * sg) % p
            for x, a in coords.items():
                if x in (x0, y0, u, w):
                    continue
                row = {}
                Gx(x, 1, row)
                if a[2] == 0 and a[3] == 0:  # x on L
                    terms = [(x0, a[0]), (y0, a[1])]
                else:
                    rep, s = G.norm(tuple((a[2] * u[t] + a[3] * w[t]) % p for t in range(6)))
                    if variant == "ti":
                        if rep == x:  # plane representative: no in-plane condition
                            continue
                        terms = [(x0, a[0]), (y0, a[1]), (rep, s)]
                    else:
                        terms = [(x0, a[0]), (y0, a[1]), (u, a[2]), (w, a[3])]
                for (b, ab) in terms:
                    if ab:
                        Gx(b, (-ab) % p, row)
                row = {k: v for k, v in row.items() if v}
                if row:
                    rows.append(row)
    return rows, frames


def to_csr(rows, n):
    indptr = np.zeros(len(rows) + 1, dtype=np.int64)
    indptr[1:] = np.cumsum([len(r) for r in rows])
    indices = np.fromiter((k for r in rows for k in r), dtype=np.int64, count=int(indptr[-1]))
    data = np.fromiter((v for r in rows for v in r.values()), dtype=np.int64, count=int(indptr[-1]))
    return indptr, indices, data


def csr_apply(csr, vec, p):
    indptr, indices, data = csr
    prod = data * vec[indices]
    return np.add.reduceat(prod, indptr[:-1]) % p if len(prod) else np.zeros(0)


def projected_dense(csr, n, m, p, t, seed):
    """S A for a seeded sparse random S (m rows, t random rows of A each, nonzero coefficients)."""
    indptr, indices, data = csr
    nrows = len(indptr) - 1
    lens = np.diff(indptr)
    rng = np.random.default_rng(seed)
    out = np.zeros((m, n), dtype=np.uint8)
    blk = 512
    for s0 in range(0, m, blk):
        s1 = min(m, s0 + blk)
        pick = rng.integers(0, nrows, size=(s1 - s0, t))
        coef = rng.integers(1, p, size=(s1 - s0, t))
        acc = np.zeros((s1 - s0) * n, dtype=np.int64)
        flat_pick = pick.ravel()
        cnt = lens[flat_pick]
        srow = np.repeat(np.repeat(np.arange(s1 - s0), t), cnt)
        cf = np.repeat(coef.ravel(), cnt)
        starts = np.repeat(indptr[flat_pick], cnt)
        off = np.arange(cnt.sum()) - np.repeat(np.cumsum(cnt) - cnt, cnt)
        pos = starts + off
        np.add.at(acc, srow * n + indices[pos], cf * data[pos])
        out[s0:s1] = (acc.reshape(s1 - s0, n) % p).astype(np.uint8)
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    variant = "both"
    if "--variant" in sys.argv:
        variant = sys.argv[sys.argv.index("--variant") + 1]
        args = [a for a in args if a != variant]
    q = int(args[0])
    seed = int(args[1]) if len(args) > 1 else 1
    p = q
    F, G, omega, pts, pid, pairs, n, var, tlines = build(q)

    # arithmetic (Teichmueller form-carry) class
    p2 = p * p
    teich = [pow(a, p, p2) for a in range(p)]
    f_ar = np.zeros(n, dtype=np.int64)
    for (a, b), col in pairs.items():
        x, y = pts[a], pts[b]
        s = 0
        for i in range(3):
            s += teich[x[i]] * teich[y[i + 3]] - teich[x[i + 3]] * teich[y[i]]
        s %= p2
        assert s % p == 0
        f_ar[col] = (s // p) % p

    # coboundary generators Phi_h, h = e_j at one point
    Bgen = np.zeros((len(pts) * 6, n), dtype=np.uint8)
    for (a, b), col in pairs.items():
        x, y = pts[a], pts[b]
        for j in range(6):
            e = tuple(1 if t == j else 0 for t in range(6))
            Bgen[b * 6 + j, col] = omega(x, e)          # h(y) = e_j: f(x, y) = omega(x, e_j)
            Bgen[a * 6 + j, col] = omega(e, y)          # h(x) = e_j: f(x, y) = omega(e_j, y)
    dimB = rank_mod_p(Bgen.copy(), p)
    BA = np.concatenate([Bgen, (f_ar % p).astype(np.uint8)[None, :]])
    dimBA = rank_mod_p(BA, p)
    log(f"dim B = {dimB}, dim(B + F f_ar) = {dimBA}")

    out = {"q": q, "seed": seed, "points": len(pts), "ti_lines": len(tlines), "pairs_n": n,
           "dim_B": dimB, "arith_outside_B": dimBA == dimB + 1}

    variants = ["ti", "emb"] if variant == "both" else [variant]
    for var_name in variants:
        rows, frames = equations(q, G, omega, pts, var, tlines, var_name)
        csr = to_csr(rows, n)
        log(f"{var_name}: {len(rows)} rows")
        # exact: rows annihilate the arithmetic class and every coboundary generator
        assert not csr_apply(csr, f_ar, p).any(), f"{var_name}: f_ar fails"
        for g in range(Bgen.shape[0]):
            assert not csr_apply(csr, Bgen[g].astype(np.int64), p).any(), f"{var_name}: Phi_h fails"
        ub = n - dimBA
        res = {"rows": len(rows), "rank_upper_bound": ub, "arith_in_Z": True, "B_in_Z": True}
        if q == 2:
            dense = np.zeros((len(rows), n), dtype=np.uint8)
            for i, r in enumerate(rows):
                for k, v in r.items():
                    dense[i, k] = v
            rk = rank_mod_p(dense.copy(), p)
            rk_flint = flint_rank(dense, p)
            assert rk == rk_flint
            res.update({"rank_exact": rk, "rank_flint_crosscheck": rk_flint,
                        "H1_dim": n - rk - dimB})
        else:
            m = ub + 60
            S = projected_dense(csr, n, m, p, t=48, seed=seed * 1000 + q)
            log(f"{var_name}: projection {S.shape} built")
            rk = rank_mod_p(S, p)
            del S
            res.update({"projection_rows": m, "projected_rank_lower_bound": rk,
                        "H1_dim_upper_bound": n - rk - dimB,
                        "H1_certified_1": rk == ub and dimBA == dimB + 1})
        log(f"{var_name}: {res}")
        out[var_name] = res

        if var_name == "emb":
            # derived word d from f: omega(b_i, D) = G(b_i) on the basis of L^perp
            kap = kappa(G)
            rng = np.random.default_rng(seed)
            H = {v: tuple(int(t) for t in rng.integers(0, p, 6)) for v in pts}
            fh = np.zeros(n, dtype=np.int64)
            for (a, b), col in pairs.items():
                x, y = pts[a], pts[b]
                fh[col] = (omega(x, H[y]) + omega(H[x], y)) % p
            dh = delta(G, H)

            def fval(fv, x, y):
                vv = var(x, y)
                return 0 if vv is None else fv[vv[0]] * vv[1] % p

            def derive(fv, li, ci):
                x0, y0, thirds, _, _ = G.lines[li]
                c, z, lam = thirds[ci]
                basis, _ = frames[li]
                rhs = [(lam * fval(fv, b, z) - fval(fv, b, x0) - c * fval(fv, b, y0)) % p for b in basis]
                # solve omega(b_i, D) = rhs_i: rows omega(b_i, e_t)
                M = [[omega(b, tuple(1 if s == t else 0 for s in range(6))) for t in range(6)] + [rhs[i]]
                     for i, b in enumerate(basis)]
                R, piv = G.rref(M)
                assert 6 not in piv
                D = [0] * 6
                for row, pc in zip(R, piv):
                    D[pc] = row[6]
                return G.canon(li, tuple(D))

            ok_ar = ok_h = True
            for li in tlines:
                for ci in range(q - 1):
                    if derive(f_ar, li, ci) != G.canon(li, tuple((-t) % p for t in kap[li][ci])):
                        ok_ar = False
                    if derive(fh, li, ci) != dh[li][ci]:
                        ok_h = False
            out["derived_d_of_arith_is_minus_kappa"] = ok_ar
            out["derived_d_of_Phi_h_is_delta_h"] = ok_h
            log(f"derived-d checks: arith={ok_ar} Phi_h={ok_h}")

    out["seconds"] = round(time.time() - T0, 1)
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
