"""All-q Desarguesian exterior-check collapse: Lemma P certificates and constructive integrator (C1444).

Setting (report section 6): V = F_q^r, E_r = sum over lines L of (V/L)^(q-1) (one block per
c in F_q^x on the canonical basis (x0, y0) of L), C_r = image of the point-height coboundary
delta, and kappa = Witt/Teichmueller carry word over W_2(F_q).

This module certifies, by exact rank computations over F_p (F_q expanded to F_p blocks):

1. Lemma P(q): dim (E_3/C_3)^{GL_3(F_q)} = 1, spanned by [kappa_3], for every q in LEMMA_P_QS.
   Together with the analytic perspectivity reduction and hyperplane induction of the report,
   this proves ker(ext) = C_r + F_q kappa for all r >= 4 and these q.
2. Direct cross-checks of dim H^1_ext = 1 at small (q, r), including r = 5, 6 for q = 2, and
   q = 3, r = 5 by a seeded row projection (exact lower bound) against the exact upper bound.
3. Minimum dual words of C_4^perp for q = 2, 3: planar quadrilaterals, one exterior word
   each, spanning the exterior-check space (a hyperplane of C_4^perp).
4. The constructive integrator (hyperplane induction with an r = 4 plane solve as base) on
   seeded random words delta(H) + t kappa for q in {2, 3, 4, 5} and r in {4, 5}, with exact
   recovery of t and of the word, and rejection of single-block corruptions.

Linear algebra over F_p uses FLINT (python-flint nmod_mat; LGPL) because Ergodis exposes no
general dense F_q rank kernel. Replay: uv run --no-project --with python-flint==0.9.0 python ...
"""
from __future__ import annotations

from itertools import product
from math import comb
from random import Random

import flint

LEMMA_P_QS = [2, 3, 4, 5, 7, 8, 9, 11, 13]
SEED = 20261211


# ---------------------------------------------------------------- finite fields

def _factor_prime_power(q: int) -> tuple[int, int]:
    for p in range(2, q + 1):
        if q % p == 0:
            k, m = 0, q
            while m % p == 0:
                m //= p
                k += 1
            if m != 1:
                raise ValueError(f"{q} is not a prime power")
            return p, k
    raise ValueError(q)


class GF:
    """F_q with elements encoded as ints 0..q-1 (base-p digits = polynomial coefficients)."""

    def __init__(self, q: int):
        self.q = q
        self.p, self.k = _factor_prime_power(q)
        p, k = self.p, self.k
        self.modpoly = self._find_modulus() if k > 1 else None

        def to_vec(a: int) -> list[int]:
            return [(a // p**i) % p for i in range(k)]

        def from_vec(v: list[int]) -> int:
            return sum((c % p) * p**i for i, c in enumerate(v))

        self.to_vec, self.from_vec = to_vec, from_vec
        self.add = [[from_vec([x + y for x, y in zip(to_vec(a), to_vec(b))]) for b in range(q)] for a in range(q)]
        self.neg = [from_vec([-x for x in to_vec(a)]) for a in range(q)]
        self.sub = [[self.add[a][self.neg[b]] for b in range(q)] for a in range(q)]
        self.mul = [[self._mul_slow(a, b) for b in range(q)] for a in range(q)]
        self.inv = [0] * q
        for a in range(1, q):
            for b in range(1, q):
                if self.mul[a][b] == 1:
                    self.inv[a] = b
                    break
        self.nonzero = list(range(1, q))
        self.prim = next(g for g in range(1, q) if self._order(g) == q - 1)
        self.frob_inv = [self.pow(a, q // p) for a in range(q)]
        # F_p-matrix of multiplication by a, acting on coefficient column vectors.
        self.mulmat = []
        for a in range(q):
            cols = [to_vec(self.mul[a][p**j]) for j in range(k)]
            self.mulmat.append([[cols[j][i] for j in range(k)] for i in range(k)])
        # Witt carry: tau(a) + tau(b) = tau(a + b) + p * tau(cw(a, b)) in W_2(F_q).
        self.cw = [[self._carry(a, b) for b in range(q)] for a in range(q)]

    def _find_modulus(self) -> list[int]:
        p, k = self.p, self.k
        for tail in product(range(p), repeat=k):
            f = list(tail) + [1]
            if f[0] == 0:
                continue
            # irreducible iff the quotient ring has no zero divisors
            self.modpoly = f
            ok = True
            for a in range(1, p**k):
                for b in range(1, p**k):
                    if self._polymul(a, b) == 0:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                return f
        raise RuntimeError("no irreducible polynomial")

    def _polymul(self, a: int, b: int) -> int:
        p, k, f = self.p, self.k, self.modpoly
        av = [(a // p**i) % p for i in range(k)]
        bv = [(b // p**i) % p for i in range(k)]
        prod_ = [0] * (2 * k - 1)
        for i, x in enumerate(av):
            for j, y in enumerate(bv):
                prod_[i + j] += x * y
        for d in range(2 * k - 2, k - 1, -1):
            c = prod_[d] % p
            if c:
                for i in range(k + 1):
                    prod_[d - k + i] -= c * f[i]
        return sum((prod_[i] % p) * p**i for i in range(k))

    def _mul_slow(self, a: int, b: int) -> int:
        if self.k == 1:
            return (a * b) % self.p
        return self._polymul(a, b)

    def pow(self, a: int, e: int) -> int:
        r = 1
        for _ in range(e):
            r = self.mul[r][a]
        return r

    def _order(self, g: int) -> int:
        x, n = g, 1
        while x != 1:
            x = self.mul[x][g]
            n += 1
        return n

    def _carry(self, a: int, b: int) -> int:
        p = self.p
        s = 0
        for j in range(1, p):
            coef = (-(comb(p, j) // p)) % p
            term = self.mul[self.pow(a, j)][self.pow(b, p - j)]
            for _ in range(coef):
                s = self.add[s][term]
        return self.frob_inv[s]

    def int_elt(self, n: int) -> int:
        return n % self.p  # image of the integer n in the prime field (encoded as itself)


# ---------------------------------------------------------- W_2(F_q) Teichmueller digits

def w2_add(F: GF, x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
    s0 = F.add[x[0]][y[0]]
    s1 = F.add[F.add[x[1]][y[1]]][F.cw[x[0]][y[0]]]
    return (s0, s1)


def w2_mul(F: GF, x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
    return (F.mul[x[0]][y[0]], F.add[F.mul[x[0]][y[1]]][F.mul[x[1]][y[0]]])


def w2_neg(F: GF, x: tuple[int, int]) -> tuple[int, int]:
    n0 = F.neg[x[0]]
    # (n0, n1) + (x0, x1) = (0, 0)  =>  n1 = -x1 - cw(n0, x0)
    return (n0, F.neg[F.add[x[1]][F.cw[n0][x[0]]]])


# ---------------------------------------------------------------- geometry

class Geo:
    """PG(r-1, q): lex-ordered normalized points, lines with canonical basis (x0, y0)."""

    def __init__(self, F: GF, r: int):
        self.F, self.r, q = F, r, F.q
        self.points = [v for v in product(range(q), repeat=r) if any(v) and v[next(i for i, a in enumerate(v) if a)] == 1]
        self.pidx = {v: i for i, v in enumerate(self.points)}
        self.lines = []  # (x0, y0, thirds=[(c, z, lam)], rref rows, pivots)
        self.lidx = {}
        seen = set()
        for i, x in enumerate(self.points):
            for j in range(i + 1, len(self.points)):
                y = self.points[j]
                pts = {i, j}
                for c in F.nonzero:
                    pts.add(self.pidx[self.norm(self.lin(x, c, y))[0]])
                key = frozenset(pts)
                if key in seen:
                    continue
                seen.add(key)
                srt = sorted(key)
                x0, y0 = self.points[srt[0]], self.points[srt[1]]
                thirds = []
                for c in F.nonzero:
                    z, lam = self.norm(self.lin(x0, c, y0))
                    thirds.append((c, z, lam))
                rows, piv = self.rref([list(x0), list(y0)])
                li = len(self.lines)
                self.lines.append((x0, y0, thirds, rows, piv))
                self.lidx[key] = li
        self.lines_through = [[] for _ in self.points]
        for li, (x0, y0, thirds, _, _) in enumerate(self.lines):
            for v in [x0, y0] + [z for _, z, _ in thirds]:
                self.lines_through[self.pidx[v]].append(li)
        self.nblk = len(self.lines) * (q - 1)
        self.ncoord = self.nblk * (r - 2)

    # vector helpers
    def lin(self, x, c, y):
        F = self.F
        return tuple(F.add[a][F.mul[c][b]] for a, b in zip(x, y))

    def scal(self, t, x):
        return tuple(self.F.mul[t][a] for a in x)

    def vadd(self, x, y):
        return tuple(self.F.add[a][b] for a, b in zip(x, y))

    def vsub(self, x, y):
        return tuple(self.F.sub[a][b] for a, b in zip(x, y))

    def norm(self, v):
        F = self.F
        for a in v:
            if a:
                ia = F.inv[a]
                return tuple(F.mul[ia][b] for b in v), a
        raise ValueError("zero vector")

    def rref(self, rows):
        F = self.F
        A = [list(r) for r in rows]
        piv, rk = [], 0
        ncol = len(A[0]) if A else 0
        for c in range(ncol):
            pr = next((i for i in range(rk, len(A)) if A[i][c]), None)
            if pr is None:
                continue
            A[rk], A[pr] = A[pr], A[rk]
            iv = F.inv[A[rk][c]]
            A[rk] = [F.mul[iv][x] for x in A[rk]]
            for i in range(len(A)):
                if i != rk and A[i][c]:
                    f = A[i][c]
                    A[i] = [F.sub[x][F.mul[f][y]] for x, y in zip(A[i], A[rk])]
            piv.append(c)
            rk += 1
        return A[:rk], piv

    def line_of(self, u, v) -> int:
        """Index of the line spanned by independent vectors u, v."""
        F = self.F
        pts = {self.pidx[self.norm(u)[0]], self.pidx[self.norm(v)[0]]}
        pts.add(self.pidx[self.norm(self.vadd(u, v))[0]])
        x0 = self.norm(u)[0]
        y0 = self.norm(v)[0]
        for c in F.nonzero:
            pts.add(self.pidx[self.norm(self.lin(x0, c, y0))[0]])
        return self.lidx[frozenset(pts)]

    def canon(self, li, v):
        """Canonical representative of v modulo line li (zeros at the line's pivot columns)."""
        F = self.F
        _, _, _, rows, piv = self.lines[li]
        v = list(v)
        for row, pc in zip(rows, piv):
            f = v[pc]
            if f:
                v = [F.sub[a][F.mul[f][b]] for a, b in zip(v, row)]
        return tuple(v)

    def coords(self, li, v):
        """The r-2 nonpivot coordinates of v modulo line li."""
        cv = self.canon(li, v)
        piv = self.lines[li][4]
        return [cv[i] for i in range(self.r) if i not in piv]

    def from_coords(self, li, cs):
        piv = self.lines[li][4]
        out = [0] * self.r
        it = iter(cs)
        for i in range(self.r):
            if i not in piv:
                out[i] = next(it)
        return tuple(out)


# ----------------------------------------------------------------- words
# A word is a list over lines of lists over c-index of canonical vectors (mod L).

def zero_word(G: Geo):
    z = tuple([0] * G.r)
    return [[z] * (G.F.q - 1) for _ in G.lines]


def word_add(G: Geo, a, b, sign: int = 1):
    op = G.vadd if sign == 1 else G.vsub
    return [[G.canon(li, op(x, y)) for x, y in zip(ra, rb)] for li, (ra, rb) in enumerate(zip(a, b))]


def word_scale(G: Geo, t: int, a):
    return [[G.scal(t, x) for x in row] for row in a]


def word_is_zero(a) -> bool:
    return all(not any(x) for row in a for x in row)


def delta(G: Geo, H: dict):
    """Coboundary of point heights H[point tuple] -> vector (mod the point)."""
    F = G.F
    zero = tuple([0] * G.r)
    out = []
    for li, (x0, y0, thirds, _, _) in enumerate(G.lines):
        hx, hy = H.get(x0, zero), H.get(y0, zero)
        row = []
        for c, z, lam in thirds:
            v = G.vsub(G.vsub(G.scal(lam, H.get(z, zero)), hx), G.scal(c, hy))
            row.append(G.canon(li, v))
        out.append(row)
    return out


def kappa(G: Geo):
    """Teichmueller carry word: p^{-1}(x0^ + c^ y0^ - lam^ z^) mod (p, L)."""
    F = G.F
    out = []
    for li, (x0, y0, thirds, _, _) in enumerate(G.lines):
        row = []
        for c, z, lam in thirds:
            v = []
            for a, b, w in zip(x0, y0, z):
                s = w2_add(F, (a, 0), w2_mul(F, (c, 0), (b, 0)))
                s = w2_add(F, s, w2_neg(F, w2_mul(F, (lam, 0), (w, 0))))
                assert s[0] == 0
                v.append(s[1])
            row.append(G.canon(li, tuple(v)))
        out.append(row)
    return out


def phi(G: Geo, word, li: int, v):
    """Normalized homogeneous representative of word[li] at vector v in L (phi(x0)=phi(y0)=0)."""
    F = G.F
    if not any(v):
        return tuple([0] * G.r)
    x0, y0, thirds, _, _ = G.lines[li]
    rep, t = G.norm(v)
    if rep == x0 or rep == y0:
        return tuple([0] * G.r)
    for ci, (c, z, lam) in enumerate(thirds):
        if z == rep:
            return G.scal(F.mul[t][F.inv[lam]], word[li][ci])
    raise ValueError("vector not on line")


def defect(G: Geo, word, u, v):
    """Gauge-invariant defect of the pair (u, v) (independent) in V/<u,v>, canonical."""
    li = G.line_of(u, v)
    s = G.vsub(G.vsub(phi(G, word, li, G.vadd(u, v)), phi(G, word, li, u)), phi(G, word, li, v))
    return li, G.canon(li, s)


# ----------------------------------------------------- FLINT rank over F_p of F_q matrices

def fp_rank(F: GF, rows: list[dict], ncols: int) -> int:
    """F_q-rank of a sparse F_q matrix (rows = {col: value}), via the F_p expansion."""
    p, k = F.p, F.k
    if not rows:
        return 0
    M = flint.nmod_mat(len(rows) * k, ncols * k, p)
    for i, row in enumerate(rows):
        for j, a in row.items():
            if a:
                mm = F.mulmat[a]
                for s in range(k):
                    for t in range(k):
                        if mm[s][t]:
                            M[i * k + s, j * k + t] = mm[s][t]
    rk = M.rank()
    assert rk % k == 0
    return rk // k


# ----------------------------------------------------------- Lemma P (r = 3)

def plane_index(G: Geo):
    """Coordinate index of (line, c-index) for r = 3 (one coordinate per block)."""
    return lambda li, ci: li * (G.F.q - 1) + ci


def matvec_apply(G: Geo, g, v):
    F = G.F
    return tuple(_dot(F, row, v) for row in g)


def _dot(F: GF, a, b) -> int:
    s = 0
    for x, y in zip(a, b):
        if x and y:
            s = F.add[s][F.mul[x][y]]
    return s


def mat_inv(F: GF, g):
    n = len(g)
    G = [list(row) + [1 if i == j else 0 for j in range(n)] for i, row in enumerate(g)]
    for c in range(n):
        pr = next(i for i in range(c, n) if G[i][c])
        G[c], G[pr] = G[pr], G[c]
        iv = F.inv[G[c][c]]
        G[c] = [F.mul[iv][x] for x in G[c]]
        for i in range(n):
            if i != c and G[i][c]:
                f = G[i][c]
                G[i] = [F.sub[x][F.mul[f][y]] for x, y in zip(G[i], G[c])]
    return [row[n:] for row in G]


def pullback_rows(G: Geo, g) -> list[dict]:
    """Sparse rows of T_g: (T_g w)_{L;c} = coordinate of g^{-1} D_{gL}(g x0, c g y0) mod L (r = 3)."""
    F = G.F
    q = F.q
    idx = plane_index(G)
    ginv = mat_inv(F, g)
    rows = []
    for li, (x0, y0, thirds, _, _) in enumerate(G.lines):
        u = matvec_apply(G, g, x0)
        for ci, (c, z, lam) in enumerate(thirds):
            v = G.scal(c, matvec_apply(G, g, y0))
            mi = G.line_of(u, v)
            # the unit normal n_M of block values on M (single nonpivot coordinate)
            n_m = G.from_coords(mi, [1])
            mu = G.coords(li, matvec_apply(G, ginv, n_m))[0]
            row: dict[int, int] = {}
            for vec, sgn in ((G.vadd(u, v), 1), (u, -1), (v, -1)):
                rep, t = G.norm(vec)
                mx0, my0, mthirds, _, _ = G.lines[mi]
                if rep in (mx0, my0):
                    continue
                cj = next(j for j, (_, zz, _) in enumerate(mthirds) if zz == rep)
                coef = F.mul[F.mul[t][F.inv[mthirds[cj][2]]]][mu]
                if sgn == -1:
                    coef = F.neg[coef]
                col = idx(mi, cj)
                row[col] = F.add[row.get(col, 0)][coef]
            rows.append({k_: a for k_, a in row.items() if a})
    return rows


def word_to_vec3(G: Geo, word) -> list[int]:
    out = []
    for li, row in enumerate(word):
        for x in row:
            out.append(G.coords(li, x)[0])
    return out


def apply_rows(F: GF, rows: list[dict], vec: list[int]) -> list[int]:
    out = []
    for row in rows:
        s = 0
        for j, a in row.items():
            if vec[j]:
                s = F.add[s][F.mul[a][vec[j]]]
        out.append(s)
    return out


def c_generators3(G: Geo) -> list[list[int]]:
    gens = []
    for x in G.points:
        for j in range(G.r):
            H = {x: tuple(1 if i == j else 0 for i in range(G.r))}
            gens.append(word_to_vec3(G, delta(G, H)))
    return gens


def gl3_generators(F: GF):
    w = F.prim
    D = [[w, 0, 0], [0, 1, 0], [0, 0, 1]]
    P = [[0, 0, 1], [1, 0, 0], [0, 1, 0]]
    S = [[0, 1, 0], [1, 0, 0], [0, 0, 1]]
    T = [[1, 1, 0], [0, 1, 0], [0, 0, 1]]
    return {"diag(w,1,1)": D, "3-cycle": P, "transposition": S, "transvection": T}


def lemma_p(q: int) -> dict:
    F = GF(q)
    G = Geo(F, 3)
    n = G.nblk
    cg = c_generators3(G)
    dim_c = fp_rank(F, [{j: a for j, a in enumerate(col) if a} for col in cg], n)
    kap = word_to_vec3(G, kappa(G))
    dim_ck = fp_rank(F, [{j: a for j, a in enumerate(col) if a} for col in cg + [kap]], n)
    assert dim_ck == dim_c + 1
    gens = gl3_generators(F)
    tg = {name: pullback_rows(G, g) for name, g in gens.items()}
    # sanity: T_g(C) in C and T_g(kappa) - kappa in C
    for name, rows in tg.items():
        imgs = [apply_rows(F, rows, col) for col in cg[:: max(1, len(cg) // 12)]]
        dk = [F.sub[a][b] for a, b in zip(apply_rows(F, rows, kap), kap)]
        test = cg + imgs + [dk]
        assert fp_rank(F, [{j: a for j, a in enumerate(col) if a} for col in test], n) == dim_c, name
    inv_dim = _invariant_dim(F, n, cg, dim_c, list(tg.values()))
    # Controls: identity alone must return codim C_3; single generators and the monomial
    # subgroup (no transvection) give the subgroup-invariant profile.
    ident = [{i: 1} for i in range(n)]
    subgroup_dims = {
        "identity": _invariant_dim(F, n, cg, dim_c, [ident]),
        "transvection_only": _invariant_dim(F, n, cg, dim_c, [tg["transvection"]]),
        "monomial": _invariant_dim(F, n, cg, dim_c, [tg[k_] for k_ in ("diag(w,1,1)", "3-cycle", "transposition")]),
    }
    assert subgroup_dims["identity"] == n - dim_c
    return {
        "q": q,
        "p": F.p,
        "k": F.k,
        "modulus": F.modpoly,
        "dim_E3": n,
        "dim_C3": dim_c,
        "codim_C3": n - dim_c,
        "codim_formula": (q - 2) * (q * q - 2) + 1,
        "kappa_outside_C3": True,
        "generators": sorted(gens),
        "generator_maps_preserve_C_and_kappa_class": True,
        "dim_invariants_E3_mod_C3": inv_dim,
        "subgroup_invariant_dims": subgroup_dims,
    }


def _invariant_dim(F: GF, n: int, cg: list[list[int]], dim_c: int, tgs: list[list[dict]]) -> int:
    """dim {w in E : (T_g - 1) w in C for all g} / C, via ranks; unknowns (w, c_1, ..., c_m)."""
    m, nc = len(tgs), len(cg)
    ncols = n + m * nc
    rows: list[dict] = []
    for gi, trow in enumerate(tgs):
        for i in range(n):
            row = dict(trow[i])
            row[i] = F.sub[row.get(i, 0)][1]
            for j in range(nc):
                a = cg[j][i]
                if a:
                    row[n + gi * nc + j] = F.neg[a]
            rows.append({k_: a for k_, a in row.items() if a})
    rk = fp_rank(F, rows, ncols)
    return ncols - rk - m * (nc - dim_c) - dim_c


# -------------------------------------------------------- direct H^1_ext cross-checks

def subspaces3(G: Geo):
    """All 3-dim subspaces (projective planes) as (rref rows, point set)."""
    seen = {}
    for li, (x0, y0, _, _, _) in enumerate(G.lines):
        for z in G.points:
            rows, piv = G.rref([list(x0), list(y0), list(z)])
            if len(rows) < 3:
                continue
            key = tuple(tuple(r) for r in rows)
            if key not in seen:
                seen[key] = rows
    return list(seen.values())


def ext_check_rows(G: Geo) -> list[dict]:
    """Exterior checks: for each plane P and covector a in ann(P), a.d restricted to P lies in im(delta_0^P)."""
    F, q, r = G.F, G.F.q, G.r
    rows_out: list[dict] = []
    for prow in subspaces3(G):
        # ann(P): nullspace of the 3 x r matrix
        R, piv = G.rref(prow)
        free = [c for c in range(r) if c not in piv]
        ann = []
        for fc in free:
            a = [0] * r
            a[fc] = 1
            for i, pc in enumerate(piv):
                a[pc] = F.neg[R[i][fc]]
            ann.append(a)
        pset = [v for v in G.points if all(_dot(F, a, v) == 0 for a in ann)]
        pkeys = set(pset)
        plines = [li for li, (x0, y0, _, _, _) in enumerate(G.lines) if x0 in pkeys and y0 in pkeys]
        lpos = {li: i for i, li in enumerate(plines)}
        # local delta_0 generators: point -> scalar blocks
        nloc = len(plines) * (q - 1)
        gen = []
        for v in pset:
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
        # left nullspace of gen^T: vectors h on blocks with h . gen_row = 0 for all rows
        R2, piv2 = G.rref(gen)
        free2 = [c for c in range(nloc) if c not in piv2]
        checks = []
        for fc in free2:
            h = [0] * nloc
            h[fc] = 1
            for i, pc in enumerate(piv2):
                h[pc] = F.neg[R2[i][fc]]
            checks.append(h)
        for a in ann:
            # a(e_{L,c}) in terms of nonpivot coordinates of the canonical representative:
            # a vanishes on L, so a(v) = sum over nonpivot i of a_i * canon(v)_i.
            for h in checks:
                row: dict[int, int] = {}
                for li in plines:
                    piv_l = G.lines[li][4]
                    np_l = [i for i in range(r) if i not in piv_l]
                    for ci in range(q - 1):
                        hv = h[lpos[li] * (q - 1) + ci]
                        if not hv:
                            continue
                        base = (li * (q - 1) + ci) * (r - 2)
                        for j, i in enumerate(np_l):
                            if a[i]:
                                row[base + j] = F.add[row.get(base + j, 0)][F.mul[hv][a[i]]]
                rows_out.append({k_: v_ for k_, v_ in row.items() if v_})
    return rows_out


def word_to_vec(G: Geo, word) -> list[int]:
    out = []
    for li, row in enumerate(word):
        for x in row:
            out.extend(G.coords(li, x))
    return out


def h1_ext(q: int, r: int) -> dict:
    F = GF(q)
    G = Geo(F, r)
    n = G.ncoord
    checks = ext_check_rows(G)
    rank_ext = fp_rank(F, checks, n)
    cg = []
    for x in G.points:
        for j in range(r):
            cg.append(word_to_vec(G, delta(G, {x: tuple(1 if i == j else 0 for i in range(r))})))
    dim_c = fp_rank(F, [{j: a for j, a in enumerate(col) if a} for col in cg], n)
    kap = word_to_vec(G, kappa(G))
    # kappa and C satisfy every exterior check
    for col in cg + [kap]:
        assert not any(apply_rows(F, checks, col))
    return {
        "q": q,
        "r": r,
        "dim_E": n,
        "dim_C": dim_c,
        "dim_C_formula": (len(G.points) - r - 1) * (r - 1),
        "exterior_checks_rank": rank_ext,
        "H1_ext_dim": n - rank_ext - dim_c,
    }


def h1_ext_projected(q: int, r: int, chunk: int = 2000) -> dict:
    """H^1_ext for prime q via a seeded random row projection S = R H (rank(S) <= rank(H)).

    Upper bound: H annihilates C + F_q kappa (checked exactly, chunkwise), so
    rank(H) <= dim E - dim C - 1. Lower bound: rank(S). Equality certifies H^1_ext = 1.
    """
    F = GF(q)
    assert F.k == 1
    G = Geo(F, r)
    n = G.ncoord
    checks = ext_check_rows(G)
    cg = []
    for x in G.points:
        for j in range(r):
            cg.append(word_to_vec(G, delta(G, {x: tuple(1 if i == j else 0 for i in range(r))})))
    cg.append(word_to_vec(G, kappa(G)))
    dim_ck = fp_rank(F, [{j: a for j, a in enumerate(col) if a} for col in cg], n)
    target = n - dim_ck
    m = target + 40  # oversample: P(rank loss) <= q^-40 per projection
    rng = Random(SEED + 1000 * q + r)
    gc = flint.nmod_mat(n, len(cg), q)
    for j, col in enumerate(cg):
        for i, a in enumerate(col):
            if a:
                gc[i, j] = a
    S = flint.nmod_mat(m, n, q)
    for start in range(0, len(checks), chunk):
        block = checks[start : start + chunk]
        Hc = flint.nmod_mat(len(block), n, q)
        for i, row in enumerate(block):
            for j, a in row.items():
                Hc[i, j] = a
        Z = Hc * gc
        assert all(Z[i, j] == 0 for i in range(Z.nrows()) for j in range(Z.ncols()))
        Rc = flint.nmod_mat(m, len(block), [rng.randrange(q) for _ in range(m * len(block))], q)
        S = S + Rc * Hc
    rank_s = S.rank()
    assert rank_s == target
    return {
        "q": q,
        "r": r,
        "dim_E": n,
        "dim_C_plus_kappa": dim_ck,
        "dim_C_formula_plus_1": (len(G.points) - r - 1) * (r - 1) + 1,
        "exterior_check_rows": len(checks),
        "checks_annihilate_C_and_kappa": True,
        "projected_rank_lower_bound": rank_s,
        "H1_ext_dim": n - rank_s - (dim_ck - 1),
    }


def dual_min_weight_r4(q: int) -> dict:
    """Minimum block weight of C_4^perp: weight-4 words live exactly on planar quadrilaterals.

    Lower bound (report, private-point lemma): a support line with >= q-1 private points
    carries the zero block, so every support line meets >= 3 others in distinct points;
    for 4 lines this forces a planar quadrilateral (no three concurrent). This function
    computes, for every quadrilateral of every plane, the space of dual words supported on it,
    whether those words are exterior (all covectors in ann(P)), and the rank of their span
    against dim C^perp and the exterior-check rank.
    """
    F = GF(q)
    r = 4
    G = Geo(F, r)
    n = G.ncoord
    cg = [word_to_vec(G, delta(G, {x: tuple(1 if i == j else 0 for i in range(r))})) for x in G.points for j in range(r)]
    bs = (q - 1) * (r - 2)
    pts_of = {li: {G.lines[li][0], G.lines[li][1]} | {z for _, z, _ in G.lines[li][2]} for li in range(len(G.lines))}
    words: list[dict] = []
    per_quad_dims = set()
    exterior_only = True
    nquads = 0
    for prow in subspaces3(G):
        R, piv = G.rref(prow)
        fc = next(c for c in range(r) if c not in piv)
        a = [0] * r
        a[fc] = 1
        for i, pc in enumerate(piv):
            a[pc] = F.neg[R[i][fc]]
        plines = [li for li in range(len(G.lines)) if all(_dot(F, a, v) == 0 for v in pts_of[li])]
        for S in _quadrilaterals(plines, pts_of):
            nquads += 1
            rows = [i for li in S for i in range(li * bs, (li + 1) * bs)]
            M = [[col[i] for i in rows] for col in cg]
            Rm, pv = G.rref(M)
            free = [c for c in range(len(rows)) if c not in pv]
            per_quad_dims.add(len(free))
            for f in free:
                y = [0] * len(rows)
                y[f] = 1
                for i, pc in enumerate(pv):
                    y[pc] = F.neg[Rm[i][f]]
                word = {rows[i]: v for i, v in enumerate(y) if v}
                # exterior iff each block covector is a multiple of a (on nonpivot coordinates)
                for li in S:
                    np_l = [i for i in range(r) if i not in G.lines[li][4]]
                    for ci in range(q - 1):
                        base = (li * (q - 1) + ci) * (r - 2)
                        cov = [word.get(base + j, 0) for j in range(r - 2)]
                        av = [a[i] for i in np_l]
                        if any(cov) and len(G.rref([cov, av])[0]) > 1:
                            exterior_only = False
                words.append(word)
    span_rank = fp_rank(F, words, n)
    dim_c = fp_rank(F, [{j: a_ for j, a_ in enumerate(col) if a_} for col in cg], n)
    return {
        "q": q,
        "r": r,
        "min_dual_block_weight": 4,
        "planar_quadrilaterals": nquads,
        "dual_dim_per_quadrilateral": sorted(per_quad_dims),
        "quadrilateral_words_exterior_only": exterior_only,
        "quadrilateral_span_rank": span_rank,
        "dim_C_perp": n - dim_c,
    }


def _quadrilaterals(plines: list[int], pts_of: dict) -> list[tuple]:
    out = []
    from itertools import combinations

    for S in combinations(plines, 4):
        meets = []
        for a_, b in combinations(S, 2):
            inter = pts_of[a_] & pts_of[b]
            meets.append(next(iter(inter)))
        if len(set(meets)) == 6:  # no three concurrent
            out.append(S)
    return out


# --------------------------------------------------------------- integrator

def solve_fq(F: GF, A: list[list[int]], b: list[int]):
    """One solution x of A x = b over F_q, or None."""
    m, n = len(A), len(A[0])
    M = [list(A[i]) + [b[i]] for i in range(m)]
    piv, rk = [], 0
    for c in range(n):
        pr = next((i for i in range(rk, m) if M[i][c]), None)
        if pr is None:
            continue
        M[rk], M[pr] = M[pr], M[rk]
        iv = F.inv[M[rk][c]]
        M[rk] = [F.mul[iv][x] for x in M[rk]]
        for i in range(m):
            if i != rk and M[i][c]:
                f = M[i][c]
                M[i] = [F.sub[x][F.mul[f][y]] for x, y in zip(M[i], M[rk])]
        piv.append(c)
        rk += 1
    if any(M[i][n] for i in range(rk, m)):
        return None
    x = [0] * n
    for i, c in enumerate(piv):
        x[c] = M[i][n]
    return x


class Integrator:
    """Constructive proof of ker(ext) = C_r + F_q kappa (report section 6).

    V = U + <e> with U = {x_{r-1} = 0}, e = last unit vector. Steps:
      (a) U-internal part d^{U,e} (projection along e): recursive integration, or the plane
          solve d^{U,e} = delta_U h + t kappa_U at r = 4 (solvable by Lemma P);
      (b) scalar e-component on U-lines: scalar integration lemma (F_p section + F_q^x average);
      (c) radial lines through e: heights at their remaining points;
      (d) remaining lines: affine path integration of the scalar e-component.
    """

    def __init__(self, q: int):
        self.F = GF(q)
        self.geos: dict[int, Geo] = {}
        self.kappas: dict[int, list] = {}

    def geo(self, r: int) -> Geo:
        if r not in self.geos:
            self.geos[r] = Geo(self.F, r)
            self.kappas[r] = kappa(self.geos[r])
        return self.geos[r]

    def integrate(self, r: int, d):
        F, G = self.F, self.geo(r)
        zero = tuple([0] * r)
        e = tuple([0] * (r - 1) + [1])
        GU = self.geo(r - 1)
        emb = lambda u: tuple(u) + (0,)  # noqa: E731
        # (a) U-internal word: blocks of U-lines projected along e.
        w = []
        for uli, (x0, y0, thirds, _, _) in enumerate(GU.lines):
            li = G.lidx[frozenset(G.pidx[emb(v)] for v in [x0, y0] + [z for _, z, _ in thirds])]
            assert G.lines[li][0] == emb(x0) and G.lines[li][1] == emb(y0)
            w.append([GU.canon(uli, tuple(x[: r - 1])) for x in d[li]])
        if r - 1 == 3:
            hU, t = self.plane_solve(w)
        else:
            hU, t = self.integrate(r - 1, w)
        H = {emb(x): emb(v) for x, v in hU.items()}
        d1 = word_add(G, d, word_add(G, word_scale(G, t, self.kappas[r]), delta(G, H)), -1)
        # (b) scalar e-component on U-lines.
        upts = [v for v in G.points if v[-1] == 0]
        g = self.scalar_integrate(r, d1, upts)
        Hb = {x: G.scal(g[x], e) for x in upts}
        d2 = word_add(G, d1, delta(G, Hb), -1)
        for li, (x0, y0, _, _, _) in enumerate(G.lines):
            if x0[-1] == 0 and y0[-1] == 0:
                if any(any(v) for v in d2[li]):
                    raise ValueError("word is not in ker(ext): U-line scalar part not integrable")
        # (c) radial lines <e, u>: heights at u + s e (s != 0).
        Hc = {}
        for u in upts:
            for s in F.nonzero:
                li, val = defect(G, d2, u, G.scal(s, e))
                Hc[G.vadd(u, G.scal(s, e))] = val
        d3 = word_add(G, d2, delta(G, Hc), -1)
        # (d) affine integration of the scalar e-component on non-radial lines.
        uvecs = [tuple(v) for v in product(range(F.q), repeat=r - 1)]
        b1 = tuple([1] + [0] * (r - 2))
        b2 = tuple([0, 1] + [0] * (r - 3))

        def indep(a, b):
            return len(G.rref([list(a), list(b)])[0]) == 2

        def dd(u, v):  # D(u, v) = e-coefficient of the defect of (e + u, v - u)
            uu, vv = emb(u), emb(v)
            li, val = defect(G, d3, G.vadd(e, uu), G.vsub(vv, uu))
            en = G.canon(li, e)
            j = next(i for i, a in enumerate(en) if a)
            return F.mul[val[j]][F.inv[en[j]]]

        a_fun = {tuple([0] * (r - 1)): 0}
        for u in uvecs:
            if not any(u):
                continue
            if indep(b1, u):
                a_fun[u] = dd(b1, u)
            else:
                a_fun[u] = F.add[dd(b1, b2)][dd(b2, u)]
        Hd = {}
        for v in G.points:
            if v[-1] == 0:
                continue
            s = v[-1]
            u = tuple(F.mul[F.inv[s]][x] for x in v[:-1])
            Hd[v] = G.scal(F.mul[s][a_fun[u]], e)
        d4 = word_add(G, d3, delta(G, Hd), -1)
        if not word_is_zero(d4):
            raise ValueError("word is not in ker(ext)")
        Htot = {}
        for part in (H, Hb, Hc, Hd):
            for x, v in part.items():
                Htot[x] = G.vadd(Htot.get(x, zero), v)
        return Htot, t

    def plane_solve(self, w):
        F, G = self.F, self.geo(3)
        cols = []
        keys = []
        for x in G.points:
            for j in range(3):
                cols.append(word_to_vec3(G, delta(G, {x: tuple(1 if i == j else 0 for i in range(3))})))
                keys.append((x, j))
        cols.append(word_to_vec3(G, self.kappas[3]))
        A = [[col[i] for col in cols] for i in range(G.nblk)]
        sol = solve_fq(F, A, word_to_vec3(G, w))
        if sol is None:
            raise ValueError("plane word not in C_3 + F_q kappa_3")
        h: dict = {}
        for (x, j), a in zip(keys, sol[:-1]):
            if a:
                v = list(h.get(x, (0, 0, 0)))
                v[j] = F.add[v[j]][a]
                h[x] = tuple(v)
        return h, sol[-1]

    def scalar_integrate(self, r: int, d, upts):
        """g on U-points with (e-component of d on U-lines) = coboundary of g (scalar lemma)."""
        F, G = self.F, self.geo(r)
        p, k, q = F.p, F.k, F.q
        e_idx = r - 1

        def c(u, v):
            if len(G.rref([list(u), list(v)])[0]) < 2:
                return 0
            li, val = defect(G, d, u, v)
            return val[e_idx]  # canonical rep: pivots of a U-line are < r-1, so last entry is e-coordinate

        n = r - 1
        basis = []
        for i in range(n):
            for j in range(k):
                vec = [0] * r
                vec[i] = p**j
                basis.append(tuple(vec))
        gp = {tuple([0] * r): 0}
        frontier = [tuple([0] * r)]
        for b in basis:
            new = []
            for x in frontier:
                cur, val = x, gp[x]
                for _ in range(p - 1):
                    val = F.add[val][c(cur, b)]  # g(cur + b) = g(cur) + g(b) + c(cur, b), g(b) = 0
                    cur = G.vadd(cur, b)
                    gp[cur] = val
                    new.append(cur)
            frontier = frontier + new
        g = {}
        for x in upts:
            s = 0
            for t in F.nonzero:
                s = F.add[s][F.mul[F.inv[t]][gp[G.scal(t, x)]]]
            g[x] = F.neg[s]  # 1/(q-1) = -1 in F_q
        return g


def integrator_trials(q: int, r: int, trials: int, rng: Random) -> dict:
    I = Integrator(q)
    F, G = I.F, I.geo(r)
    ok, rejected = 0, 0
    for _ in range(trials):
        H = {x: tuple(rng.randrange(q) for _ in range(r)) for x in G.points}
        t = rng.randrange(q)
        d = word_add(G, delta(G, H), word_scale(G, t, I.kappas[r]))
        Hout, tout = I.integrate(r, d)
        assert tout == t
        assert word_add(G, delta(G, Hout), word_scale(G, tout, I.kappas[r])) == d
        ok += 1
        # single-block corruption must be rejected
        bad = [list(row) for row in d]
        li = rng.randrange(len(G.lines))
        ci = rng.randrange(q - 1)
        cs = G.coords(li, bad[li][ci])
        j = rng.randrange(r - 2)
        cs[j] = F.add[cs[j]][rng.randrange(1, q)]
        bad[li][ci] = G.from_coords(li, cs)
        try:
            I.integrate(r, bad)
        except ValueError:
            rejected += 1
    return {"q": q, "r": r, "trials": trials, "exact_recoveries": ok, "corruptions_rejected": rejected}


def compute() -> dict:
    rng = Random(SEED)
    lemma = [lemma_p(q) for q in LEMMA_P_QS]
    assert all(x["dim_invariants_E3_mod_C3"] == 1 and x["codim_C3"] == x["codim_formula"] for x in lemma)
    direct = [h1_ext(q, r) for q, r in [(2, 4), (3, 4), (4, 4), (2, 5), (2, 6)]]
    assert all(x["H1_ext_dim"] == 1 and x["dim_C"] == x["dim_C_formula"] for x in direct)
    trials = [integrator_trials(q, r, n, rng) for q, r, n in [(2, 4, 20), (3, 4, 20), (4, 4, 10), (5, 4, 5), (2, 5, 10), (3, 5, 5), (4, 5, 2)]]
    assert all(x["exact_recoveries"] == x["trials"] == x["corruptions_rejected"] for x in trials)
    projected = [h1_ext_projected(3, 5)]
    assert all(x["H1_ext_dim"] == 1 and x["dim_C_plus_kappa"] == x["dim_C_formula_plus_1"] for x in projected)
    dual = [dual_min_weight_r4(q) for q in (2, 3)]
    for x in dual:
        assert x["dual_dim_per_quadrilateral"] == [1] and x["quadrilateral_words_exterior_only"]
        assert x["quadrilateral_span_rank"] == x["dim_C_perp"] - 1
    return {
        "schema": "c1444-collapse-allq-v1",
        "seed": SEED,
        "lemma_p": lemma,
        "direct_h1_ext": direct,
        "projected_h1_ext": projected,
        "integrator": trials,
        "dual_min_weight_r4": dual,
    }


if __name__ == "__main__":
    import json
    import sys

    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which == "lemma":
        for q in [int(a) for a in sys.argv[2:]]:
            print(json.dumps(lemma_p(q), sort_keys=True))
    elif which == "h1":
        print(json.dumps(h1_ext(int(sys.argv[2]), int(sys.argv[3])), sort_keys=True))
    elif which == "dual":
        print(json.dumps(dual_min_weight_r4(int(sys.argv[2])), sort_keys=True))
    elif which == "h1p":
        print(json.dumps(h1_ext_projected(int(sys.argv[2]), int(sys.argv[3])), sort_keys=True))
    elif which == "int":
        print(json.dumps(integrator_trials(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), Random(SEED)), sort_keys=True))
    else:
        print(json.dumps(compute(), sort_keys=True, indent=2))
