"""Fano-surface geometry over F_p (copy of detector-23/geometry.py; C1391: p from the environment).

Everything here is implemented from the published formulas (tower paper, imported geometry;
Selmer paper, Section 2), not from the code of the Selmer paper's verification package.

Conventions
-----------
* Labels 0..5 = points (inf,0,1,4,2,3) of P^1(F_5); coordinates X_0..X_5 on Q^P; H = {sum X = 0}.
* Cubic V_theta: sum X_q^3 + theta * sum_{tau in O} prod_{q in tau} X_q, O = A5-orbit of {inf,0,1}.
* g in A5 acts on vectors by (g v)_q = v_{g^{-1} q}; on lines by the induced map.
* Frobenius F raises coordinates to the p-th power.  A line L is hF-fixed iff h F(L) = L.
* hF-fixed lines = F_p-rational lines of the twist: U_h = {v in K^6 : h F(v) = v} is an
  F_p-form of K^6 (K = F_{p^{2n}}, n = ord h); a line is hF-fixed iff it is spanned by vectors
  of U_h (Galois descent, (hF)^n = F^n).  We enumerate F_p-lines on the cubic restricted to
  P(U_h cap H), which has F_p coefficients because the cubic and H are A5-invariant.
* Edge map f45 by the incidence recipe:  (a,b,x,y,w) with X = (a+x,a-x,b+y,b-y,-a-b+w,-a-b-w);
  project L from l0 = {a=b=x=0} to [a:b:x]; intersect with Q0: L_y L_w = theta^2 x^2;
  at each intersection point normalize L_w = 1, u = theta x, and the L-point lam(a,b,x)+(y,w)
  gives D_k = (u, (w + u y)/lam);  rho(u,r) = (k^2(alpha u^2 + beta/3), k^3 alpha r);
  f45(L) = rho(D_1) + rho(D_2) on R_t.
* f_ij = f45 o g^{-1} for g in A5 with g(4)=i, g(5)=j.
"""
import os

import numpy as np

from a5 import A5, ORBIT_O, compose, inverse, order
from gf import GF

P = int(os.environ["CERT_P"])  # C1391: was the constant 23


# ----------------------------------------------------------------------------- prime-field helpers
def inv_p(a, p=P):
    return pow(a % p, -1, p)


def rref_mod(rows, p=P):
    """Reduced row echelon form of a list of int rows mod p; returns (rref_rows, pivots)."""
    M = [list(map(lambda v: v % p, r)) for r in rows]
    piv, rr = [], 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        pr = next((i for i in range(rr, len(M)) if M[i][c]), None)
        if pr is None:
            continue
        M[rr], M[pr] = M[pr], M[rr]
        iv = inv_p(M[rr][c], p)
        M[rr] = [(v * iv) % p for v in M[rr]]
        for i in range(len(M)):
            if i != rr and M[i][c]:
                f = M[i][c]
                M[i] = [(vi - f * vr) % p for vi, vr in zip(M[i], M[rr])]
        piv.append(c)
        rr += 1
    return M[:rr], piv


def kernel_mod(rows, ncol, p=P):
    """Basis of {v : rows . v = 0} mod p."""
    R, piv = rref_mod(rows, p) if rows else ([], [])
    free = [c for c in range(ncol) if c not in piv]
    basis = []
    for fcol in free:
        v = [0] * ncol
        v[fcol] = 1
        for r, pc in zip(R, piv):
            v[pc] = (-r[fcol]) % p
        basis.append(v)
    return basis


# ----------------------------------------------------------------------------- elliptic curves
class Curve:
    """y^2 = x^3 + A x + B over a field K (A, B in F_p).  Points: None = O, else (x, y)."""

    def __init__(self, K, A, B):
        self.K, self.A, self.B = K, K.c(A), K.c(B)

    def on(self, Pt):
        if Pt is None:
            return True
        K = self.K
        x, y = Pt
        return K.sq(y) == K.add(K.add(K.mul(K.sq(x), x), K.mul(self.A, x)), self.B)

    def neg(self, Pt):
        return None if Pt is None else (Pt[0], self.K.neg(Pt[1]))

    def add(self, P1, P2):
        K = self.K
        if P1 is None:
            return P2
        if P2 is None:
            return P1
        x1, y1 = P1
        x2, y2 = P2
        if x1 == x2:
            if K.add(y1, y2) == K.zero:
                return None
            lam = K.div(K.add(K.smul(3, K.sq(x1)), self.A), K.smul(2, y1))
        else:
            lam = K.div(K.sub(y2, y1), K.sub(x2, x1))
        x3 = K.sub(K.sub(K.sq(lam), x1), x2)
        y3 = K.sub(K.mul(lam, K.sub(x1, x3)), y1)
        return (x3, y3)

    def mul(self, n, Pt):
        if n < 0:
            return self.mul(-n, self.neg(Pt))
        R, Q = None, Pt
        while n:
            if n & 1:
                R = self.add(R, Q)
            Q = self.add(Q, Q)
            n >>= 1
        return R


def root_curve_coeffs(t, p=P):
    d = (t - 5) % p
    A = (-27 * d * d * (t + 3) * (t + 27)) % p
    B = (54 * d**3 * (t + 27) * (t * t + 18 * t - 27)) % p
    return A, B


def fp_points(A, B, p=P):
    pts = [None]
    for x in range(p):
        rhs = (x**3 + A * x + B) % p
        for y in range(p):
            if (y * y) % p == rhs:
                pts.append((x, y))
    return pts


# ----------------------------------------------------------------------------- marking data
class Marking:
    """Data of a marked member at a residue s mod p (theta = a_s = 6/(s-1), t = s^2)."""

    def __init__(self, s, p=P):
        self.s, self.p = s % p, p
        assert (s - 1) % p
        self.theta = (6 * inv_p(s - 1, p)) % p
        self.t = (s * s) % p
        th = self.theta
        self.m = (th * th + 3 * th + 9) % p
        assert th and self.m, "theta and m must be nonzero"
        self.k = (18 * (s * s + 3) * inv_p(s - 1, p)) % p
        # Phi coefficients from the defining formula, computed mod p by interpolation
        self.alpha, self.beta, self.gamma, self.delta = self._phi_coeffs()
        self.A, self.B = root_curve_coeffs(self.t, p)

    def Phi(self, v):
        p, th, m = self.p, self.theta, self.m
        mi = inv_p(m, p)
        a = ((-3 * v - th - 3) * mi) % p
        b = (((th + 3) * v + th) * mi) % p
        Pab = (th * (a**3 + a * a * b - 2 * a * b * b - b**3) - 3 * a * b * (a + b)) % p
        return (-Pab - (3 * a - th * b) * v * inv_p(th * th, p)) % p

    def _phi_coeffs(self):
        p = self.p
        vals = [self.Phi(v) for v in range(4)]
        # solve Vandermonde for cubic coefficients (delta, gamma, beta, alpha)
        rows = [[pow(v, e, p) for e in range(4)] + [vals[v]] for v in range(4)]
        R, _ = rref_mod(rows, p)
        delta, gamma, beta, alpha = (R[i][4] for i in range(4))
        return alpha, beta, gamma, delta

    def admissibility(self):
        p = self.p
        # separable cubic with nonzero constant term: discriminant of alpha v^3+beta v^2+gamma v+delta
        a, b, c, d = self.alpha, self.beta, self.gamma, self.delta
        disc = (b * b * c * c - 4 * a * c**3 - 4 * b**3 * d - 27 * a * a * d * d + 18 * a * b * c * d) % p
        discR = (-16 * (4 * self.A**3 + 27 * self.B**2)) % p
        return {
            "s": self.s, "theta": self.theta, "t": self.t, "m": self.m, "k": self.k,
            "Phi": [a, b, c, d], "Phi_disc": disc, "Phi_const": d,
            "R": [self.A, self.B], "R_disc": discR,
            "s2_plus_3": (self.s**2 + 3) % p,
            "ok": bool(a and disc and d and discR and (self.s**2 + 3) % p),
        }


# ----------------------------------------------------------------------------- the cubic
def cubic_K(K, theta, X):
    """Evaluate the cubic at a K-vector X (labels 0..5)."""
    s = K.zero
    for q in range(6):
        s = K.add(s, K.mul(K.sq(X[q]), X[q]))
    g = K.zero
    for (i, j, k) in ORBIT_O:
        g = K.add(g, K.mul(K.mul(X[i], X[j]), X[k]))
    return K.add(s, K.smul(theta, g))


# ----------------------------------------------------------------------------- twisted form
def _subfield_generator(K, k):
    """An element gamma of K generating F_{p^k} (k | K.N)."""
    N, p = K.N, K.p
    from itertools import product as _prod
    for coeffs in _prod(range(p), repeat=N):
        z = tuple(reversed(coeffs))
        # trace from K to F_{p^k}
        gm = K.zero
        cur = z
        for _ in range(N // k):
            gm = K.add(gm, cur)
            cur = K.frob(cur, k)
        ok = all(K.frob(gm, j) != gm for j in range(1, k) if k % j == 0)
        if ok and K.frob(gm, k) == gm:
            return gm
    raise ValueError("no subfield generator")


def twisted_basis(K, h):
    """F_p-basis (6 vectors in K^6) of U_h = {v : h F(v) = v}, v_{h(q)} = v_q^p."""
    seen, basis = set(), []
    for q0 in range(6):
        if q0 in seen:
            continue
        cyc = [q0]
        while h[cyc[-1]] != q0:
            cyc.append(h[cyc[-1]])
        seen.update(cyc)
        k = len(cyc)
        gam = K.one if k == 1 else _subfield_generator(K, k)
        for i in range(k):
            gi = K.pow(gam, i)
            v = [K.zero] * 6
            cur = gi
            for qq in cyc:
                v[qq] = cur
                cur = K.frob(cur)
            basis.append(v)
    return basis


def _lin_mul(K, polys_a, polys_b):
    out = {}
    for ea, ca in polys_a.items():
        for eb, cb in polys_b.items():
            e = tuple(x + y for x, y in zip(ea, eb))
            out[e] = K.add(out.get(e, K.zero), K.mul(ca, cb))
    return out


def twisted_cubic(K, theta, h):
    """Return (Bp, coeffs): Bp = 5 K^6-vectors spanning U_h cap H over F_p, and the cubic in
    F_p-coordinates c (5 variables) as {exponent tuple: int}."""
    B = twisted_basis(K, h)
    sums = []
    for v in B:
        sv = K.zero
        for q in range(6):
            sv = K.add(sv, v[q])
        assert K.is_prime_field(sv)
        sums.append(sv[0])
    ker = kernel_mod([sums], 6)
    assert len(ker) == 5
    Bp = []
    for kv in ker:
        vec = [K.zero] * 6
        for j in range(6):
            if kv[j]:
                vec = [K.add(vec[q], K.smul(kv[j], B[j][q])) for q in range(6)]
        Bp.append(vec)
    # linear forms X_q(c) = sum_j c_j Bp[j][q]
    lin = []
    for q in range(6):
        lin.append({tuple(1 if jj == j else 0 for jj in range(5)): Bp[j][q] for j in range(5)})
    poly = {}

    def acc(dct, scale):
        for e, cf in dct.items():
            poly[e] = K.add(poly.get(e, K.zero), K.smul(scale, cf))

    for q in range(6):
        acc(_lin_mul(K, _lin_mul(K, lin[q], lin[q]), lin[q]), 1)
    for (i, j, k) in ORBIT_O:
        acc(_lin_mul(K, _lin_mul(K, lin[i], lin[j]), lin[k]), theta)
    coeffs = {}
    for e, cf in poly.items():
        assert K.is_prime_field(cf), "twisted cubic not defined over F_p"
        if cf[0]:
            coeffs[e] = cf[0]
    return Bp, coeffs


def sym_tensor(coeffs, p=P):
    """Symmetric 5x5x5 tensor T with G(c) = sum T_abc c_a c_b c_c."""
    from itertools import permutations
    T = np.zeros((5, 5, 5), dtype=np.int64)
    for e, cf in coeffs.items():
        idx = [j for j in range(5) for _ in range(e[j])]
        perms = set(permutations(idx))
        share = (cf * inv_p(len(perms), p)) % p
        for pm in perms:
            T[pm] = (T[pm] + share) % p
    return T


def projective_points(n, p=P):
    """All normalized vectors of P^{n-1}(F_p) (first nonzero coordinate 1), as an int array."""
    out = []
    for lead in range(n):
        free = n - lead - 1
        grid = np.indices((p,) * free).reshape(free, -1).T if free else np.zeros((1, 0), dtype=np.int64)
        block = np.zeros((grid.shape[0], n), dtype=np.int64)
        block[:, lead] = 1
        block[:, lead + 1:] = grid
        out.append(block)
    return np.concatenate(out)


def eval_cubic_T(T, pts, p=P):
    tmp = np.einsum("abc,nc->nab", T, pts) % p
    tmp = np.einsum("nab,nb->na", tmp, pts) % p
    return np.einsum("na,na->n", tmp, pts) % p


def line_key(P1, P2, p=P):
    R, _ = rref_mod([list(P1), list(P2)], p)
    assert len(R) == 2
    return tuple(tuple(r) for r in R)


def enumerate_lines(T, p=P):
    """All F_p-rational lines on the cubic {T(c,c,c)=0} in P^4.  Returns sorted list of keys
    (2x5 RREF tuples) and the number of F_p-points."""
    pts = projective_points(5, p)
    vals = eval_cubic_T(T, pts, p)
    on = pts[vals == 0]
    dirs = projective_points(3, p)  # P^2 directions in the tangent complement
    lines = set()
    for Pt in on:
        grad = (np.einsum("abc,b,c->a", T, Pt, Pt)) % p
        Mp = (np.einsum("abc,a->bc", T, Pt)) % p
        ker = kernel_mod([list(map(int, grad))], 5)
        # complement of Pt inside ker: take ker basis, drop one vector dependent with Pt
        span = rref_mod([list(map(int, Pt))] + ker, p)[0]
        assert len(span) == 4
        # basis of ker / <Pt>: choose 3 of the ker vectors independent mod Pt
        comp = []
        cur = [list(map(int, Pt))]
        for kv in ker:
            if len(rref_mod(cur + [kv], p)[0]) > len(cur):
                cur.append(kv)
                comp.append(kv)
        assert len(comp) == 3
        C = np.array(comp, dtype=np.int64)
        Q = (dirs @ C) % p  # candidate directions
        quad = np.einsum("nb,bc,nc->n", Q, Mp, Q) % p
        cand = Q[quad == 0]
        if len(cand) == 0:
            continue
        cub = eval_cubic_T(T, cand, p)
        for Qv in cand[cub == 0]:
            lines.add(line_key(list(map(int, Pt)), list(map(int, Qv)), p))
    return sorted(lines), int(len(on))


# ----------------------------------------------------------------------------- lines over K
def lift_line(K, Bp, key):
    """Map an F_p-line (2x5 key) in U_h cap H to two K^6 spanning vectors."""
    vecs = []
    for row in key:
        v = [K.zero] * 6
        for j in range(5):
            if row[j]:
                v = [K.add(v[q], K.smul(row[j], Bp[j][q])) for q in range(6)]
        vecs.append(v)
    return vecs


def act(g, v):
    """(g v)_q = v_{g^{-1} q}  <=>  new[g[q]] = v[q]."""
    out = [None] * 6
    for q in range(6):
        out[g[q]] = v[q]
    return out


def edge_group_elements():
    """For each ordered pair (i,j), the two g in A5 with g(4)=i, g(5)=j."""
    table = {}
    for g in A5:
        table.setdefault((g[4], g[5]), []).append(g)
    assert all(len(v) == 2 for v in table.values()) and len(table) == 30
    return table


EDGE_G = edge_group_elements()


class Degenerate(Exception):
    pass


class EdgeEvaluator:
    def __init__(self, K, mk, sign=1):
        self.K, self.mk, self.sign = K, mk, sign
        self.R = Curve(K, mk.A, mk.B)
        self.half = K.inv(K.c(2))
        th = mk.theta
        self.th = K.c(th)
        self.th2 = K.c(th * th)
        self.k2 = K.c(mk.k * mk.k)
        self.k3a = K.c(sign * mk.k**3 * mk.alpha)
        self.alpha = K.c(mk.alpha)
        self.beta3 = K.c(mk.beta * inv_p(3))
        self.stats = {"direct": 0, "degenerate": 0}

    def _abxyw(self, X):
        K, h = self.K, self.half
        a = K.mul(K.add(X[0], X[1]), h)
        x = K.mul(K.sub(X[0], X[1]), h)
        b = K.mul(K.add(X[2], X[3]), h)
        y = K.mul(K.sub(X[2], X[3]), h)
        w = K.mul(K.sub(X[4], X[5]), h)
        return a, b, x, y, w

    def _LyLw(self, a, b):
        K, mk = self.K, self.mk
        Ly = K.add(K.smul(mk.theta, a), K.smul(mk.theta + 3, b))
        Lw = K.neg(K.add(K.smul(mk.theta + 3, a), K.smul(3, b)))
        return Ly, Lw

    def f45(self, V1, V2):
        """f45 on the line spanned by K^6 vectors V1, V2; raises Degenerate off the incidence open."""
        K = self.K
        c1, c2 = self._abxyw(V1), self._abxyw(V2)
        # L must miss l0: projections (a,b,x) independent
        p1, p2 = c1[:3], c2[:3]
        minors = [K.sub(K.mul(p1[i], p2[j]), K.mul(p1[j], p2[i])) for (i, j) in ((0, 1), (0, 2), (1, 2))]
        if all(mm == K.zero for mm in minors):
            raise Degenerate("meets l0")
        Ly1, Lw1 = self._LyLw(c1[0], c1[1])
        Ly2, Lw2 = self._LyLw(c2[0], c2[1])
        # Q(mu,nu) = (mu Ly1+nu Ly2)(mu Lw1+nu Lw2) - th^2 (mu x1+nu x2)^2
        A = K.sub(K.mul(Ly1, Lw1), K.mul(self.th2, K.sq(c1[2])))
        C = K.sub(K.mul(Ly2, Lw2), K.mul(self.th2, K.sq(c2[2])))
        Bq = K.sub(K.add(K.mul(Ly1, Lw2), K.mul(Ly2, Lw1)), K.smul(2, K.mul(self.th2, K.mul(c1[2], c2[2]))))
        disc = K.sub(K.sq(Bq), K.smul(4, K.mul(A, C)))
        if disc == K.zero:
            raise Degenerate("tangent to Q0")
        if A == K.zero and C == K.zero:
            roots = [(K.one, K.zero), (K.zero, K.one)]
        elif A == K.zero:
            # A mu^2 + B mu nu + C nu^2 with A=0: nu*(B mu + C nu)=0 -> (1,0) and (C, -B)
            roots = [(K.one, K.zero), (C, K.neg(Bq))]
        else:
            sq = K.sqrt(disc)
            inv2A = K.inv(K.smul(2, A))
            roots = [(K.mul(K.add(K.neg(Bq), sq), inv2A), K.one), (K.mul(K.sub(K.neg(Bq), sq), inv2A), K.one)]
        total = None
        for mu, nu in roots:
            pt = [K.add(K.mul(mu, u1), K.mul(nu, u2)) for u1, u2 in zip(c1, c2)]
            a, b, x, y, w = pt
            Ly, Lw = self._LyLw(a, b)
            if Lw == K.zero:
                raise Degenerate("Q0 point with L_w = 0 (D at infinity)")
            il = K.inv(Lw)
            # normalized: (a,b,x)/Lw with lam = 1 relative to the normalized triple
            xn, yn, wn = K.mul(x, il), K.mul(y, il), K.mul(w, il)
            u = K.mul(self.th, xn)
            r = K.add(wn, K.mul(u, yn))
            u2 = K.sq(u)
            # self-check: (u, r) on D: r^2 = Phi(u^2)
            phi = K.add(K.mul(K.add(K.mul(K.add(K.mul(self.alpha, u2), K.c(self.mk.beta)), u2), K.c(self.mk.gamma)), u2), K.c(self.mk.delta))
            assert K.sq(r) == phi, "incidence point not on D"
            Pt = (K.mul(self.k2, K.add(K.mul(self.alpha, u2), self.beta3)), K.mul(self.k3a, r))
            assert self.R.on(Pt)
            total = self.R.add(total, Pt)
        return total

    def fij(self, i, j, L):
        """f_ij(L) = f45(g^{-1} L) with g(4)=i, g(5)=j; tries both g, then -f_ji."""
        for (a_, b_, sgn) in ((i, j, 1), (j, i, -1)):
            for g in EDGE_G[(a_, b_)]:
                gi = inverse(g)
                try:
                    val = self.f45(act(gi, L[0]), act(gi, L[1]))
                    self.stats["direct"] += 1
                    return val if sgn == 1 else self.R.neg(val)
                except Degenerate:
                    self.stats["degenerate"] += 1
        raise Degenerate("all direct routes degenerate for (%d,%d)" % (i, j))

    def fi5(self, i, L, route="direct"):
        """f_{i5}(L).  route='direct' tries direct evaluations, then triangles f_ij + f_j5.
        route=('tri', j) forces a triangle route f_ij + f_j5, through j first and, if that is
        off the incidence open, through the other labels in increasing order (never the direct
        route); fallbacks are counted in stats['tri_fallback']."""
        if route == "direct":
            try:
                return self.fij(i, 5, L)
            except Degenerate:
                pass
            for j in range(5):
                if j == i:
                    continue
                try:
                    return self.R.add(self.fij(i, j, L), self.fij(j, 5, L))
                except Degenerate:
                    continue
            raise Degenerate("no route for f_%d5" % i)
        _, j0 = route
        order_j = [j0] + [j for j in range(5) if j not in (i, j0)]
        for n, j in enumerate(order_j):
            try:
                val = self.R.add(self.fij(i, j, L), self.fij(j, 5, L))
                if n:
                    self.stats["tri_fallback"] = self.stats.get("tri_fallback", 0) + 1
                return val
            except Degenerate:
                continue
        raise Degenerate("no triangle route for f_%d5" % i)


__all__ = [
    "Marking", "Curve", "GF", "EdgeEvaluator", "twisted_cubic", "sym_tensor", "enumerate_lines",
    "lift_line", "act", "compose", "inverse", "order", "fp_points", "Degenerate",
]
