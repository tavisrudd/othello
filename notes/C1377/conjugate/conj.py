"""C1377: the local class of X_t = (Z_s + Z_{-s})/2 at a prime p for a parameter t whose
marking s = sqrt(t) is NOT in F_p (conjugate markings), and the old route as a control.

Formula evaluated (notes/C1377/conjugate.md, section 1).  k = F_p, k2 = F_{p^2}, S = Fano
surface of V_s over k2, F = p-power map on coordinates (it maps S to the Fano surface of
V_{-s}), g a coordinate permutation of PGL_2(F_5) outside PSL_2(F_5) (it maps that surface
back to S).  For every such g and 0 <= i <= 4

    m_{g,i}(l_S) = gamma_s^2 b_{g,i},     b_{g,i} = sum_{h in A5} c_h chi(Tr_{k2/k} sigma_{hg,i}),
    sigma_{g,i} = sum_{L in S(kbar), gF(L) = L} f_{i5}(L)   in R(k2),

and Theta([X_t]) = gamma_s^2 N / 10 with N = sum v_{g,i} b_{g,i}, sum v m = D on L.

Modes (canonical JSON on stdout):
  python3 conj.py conjugate P T        odd coset, s = sqrt(T) in F_{P^2} \\ F_P
  python3 conj.py rational P S         A_5, marking S in F_P (the appendix route, generalized code)
  python3 conj.py geometry P T         conjugate case without the character chi: fixed-line
                                       counts against the Lefschetz numbers, swap relation,
                                       triangle relation (no condition on #R)
Option --twist (conjugate mode): use the anti-trace sigma - F(sigma), a point of the quadratic
twist of R over F_p, and a character of that group (needs 7 | p+1+a).
Option --neg (conjugate and geometry modes): use the other square root of T in every field;
the output must not change, apart from the counts of the sampled checks.

Reused unmodified from papers/sym5-griffiths-density/verification/detector-23: gf.py, a5.py,
detector_la.py, and from geometry.py the functions that do not hard-wire p = 23.  The
functions twisted_cubic, enumerate_lines and the class Edge below are copies of the
corresponding code of geometry.py with the prime as a parameter and theta in F_{p^2}.
"""
import json
import sys
from pathlib import Path

import numpy as np

from la_odd import A5, DET, ELL, ODD, System, la  # noqa: F401  (also sets sys.path)
from a5 import IDENT, ORBIT_O, compose, from_oneline, inverse, nfix, order  # noqa: E402
from geometry import (Curve, Degenerate, EdgeEvaluator, act, eval_cubic_T, kernel_mod,  # noqa: E402
                      lift_line, line_key, projective_points, rref_mod, root_curve_coeffs,
                      sym_tensor, twisted_basis, _lin_mul)
from gf import GF  # noqa: E402


def conj(k, h):
    return compose(compose(k, h), inverse(k))


def class_reps(group):
    """First element (sorted) of each A_5-conjugacy class of the given set of permutations."""
    reps, seen = [], set()
    for g in sorted(group):
        if g in seen:
            continue
        reps.append(g)
        seen.update(conj(k, g) for k in A5)
    return reps


def cycle_type(g):
    seen, out = set(), []
    for i in range(6):
        if i in seen:
            continue
        n, j = 0, i
        while j not in seen:
            seen.add(j)
            j = g[j]
            n += 1
        out.append(n)
    return "".join(map(str, sorted(out, reverse=True)))


def name(g):
    return "".join(map(str, g))


# ----------------------------------------------------------------------------- marking over K
class KMarking:
    """Marking data with s in a field K containing F_p(s); t = s^2 in F_p."""

    def __init__(self, K, s, t):
        p = K.p
        self.K, self.s, self.t, self.p = K, s, t % p, p
        assert K.sq(s) == K.c(t)
        one = K.one
        self.theta = th = K.div(K.c(6), K.sub(s, one))
        self.m = K.add(K.add(K.sq(th), K.smul(3, th)), K.c(9))
        self.cub = K.add(K.add(K.add(K.mul(K.sq(th), th), K.smul(3, K.sq(th))), K.smul(-27 % p, th)), K.c(-54))
        self.k = K.div(K.smul(18, K.add(K.sq(s), K.c(3))), K.sub(s, one))
        self.A, self.B = root_curve_coeffs(self.t, p)
        self.alpha, self.beta, self.gamma, self.delta = self._phi_coeffs()

    def Phi(self, v):
        K, th = self.K, self.theta
        mi = K.inv(self.m)
        a = K.mul(K.neg(K.add(K.add(K.smul(3, v), th), K.c(3))), mi)
        b = K.mul(K.add(K.mul(K.add(th, K.c(3)), v), th), mi)
        a2, b2 = K.sq(a), K.sq(b)
        cubic = K.sub(K.sub(K.add(K.mul(a2, a), K.mul(a2, b)), K.smul(2, K.mul(a, b2))), K.mul(b2, b))
        Pab = K.sub(K.mul(th, cubic), K.smul(3, K.mul(K.mul(a, b), K.add(a, b))))
        lin = K.div(K.mul(K.sub(K.smul(3, a), K.mul(th, b)), v), K.sq(th))
        return K.neg(K.add(Pab, lin))

    def _phi_coeffs(self):
        """Coefficients (alpha, beta, gamma, delta) of the cubic Phi, by Lagrange interpolation
        at v = 0, 1, 2, 3 (finite differences)."""
        K = self.K
        f = [self.Phi(K.c(v)) for v in range(4)]
        d1 = [K.sub(f[i + 1], f[i]) for i in range(3)]
        d2 = [K.sub(d1[i + 1], d1[i]) for i in range(2)]
        d3 = K.sub(d2[1], d2[0])
        i2, i6 = K.inv(K.c(2)), K.inv(K.c(6))
        # f(v) = f0 + d1 v + d2 v(v-1)/2 + d3 v(v-1)(v-2)/6
        c3 = K.mul(d3, i6)
        c2 = K.mul(d2[0], i2)
        alpha = c3
        beta = K.sub(c2, K.smul(3, c3))
        gamma = K.add(K.sub(d1[0], c2), K.smul(2, c3))
        delta = f[0]
        for v in range(4, 7):
            x = K.c(v)
            val = K.add(K.mul(K.add(K.mul(K.add(K.mul(alpha, x), beta), x), gamma), x), delta)
            assert val == self.Phi(x), "Phi is not a cubic"
        return alpha, beta, gamma, delta

    def conditions(self):
        """Scalar conditions of a good residue, for this marking."""
        K, p = self.K, self.p
        a, b, c, d = self.alpha, self.beta, self.gamma, self.delta
        mul, sm = K.mul, K.smul
        terms = [mul(K.sq(b), K.sq(c)), sm(-4 % p, mul(a, mul(K.sq(c), c))),
                 sm(-4 % p, mul(mul(K.sq(b), b), d)), sm(-27 % p, mul(K.sq(a), K.sq(d))),
                 sm(18, mul(mul(a, b), mul(c, d)))]
        disc = K.zero
        for term in terms:
            disc = K.add(disc, term)
        z = K.zero
        t = self.t
        flags = {"t(t+27)(t-5)": t * (t + 27) * (t - 5) % p != 0, "s^2+3": (t + 3) % p != 0,
                 "theta": self.theta != z, "mu": self.m != z, "theta^3+3theta^2-27theta-54": self.cub != z,
                 "Phi_leading": a != z, "Phi_disc": disc != z, "Phi_const": d != z}
        return {"nonzero": flags, "ok": all(flags.values())}


def marking_in(K, t, neg=False):
    """The marking for a square root of t in K (K of even degree; t a non-square of F_p):
    the root returned by K.sqrt, or its negative."""
    s = K.sqrt(K.c(t))
    return KMarking(K, K.neg(s) if neg else s, t)


# ----------------------------------------------------------------------------- the cubic
def cubic_K(K, theta, X):
    s = K.zero
    for q in range(6):
        s = K.add(s, K.mul(K.sq(X[q]), X[q]))
    g = K.zero
    for (i, j, k) in ORBIT_O:
        g = K.add(g, K.mul(K.mul(X[i], X[j]), X[k]))
    return K.add(s, K.mul(theta, g))


def twisted_cubic(K, theta, h):
    """(Bp, coeffs): Bp = 5 vectors of K^6 spanning U_h cap H over F_p, U_h = {v : hF(v) = v},
    and the cubic p_3 + theta g_3 on it in F_p-coordinates, divided by its first nonzero
    coefficient.  It is asserted that the normalized cubic has coefficients in F_p: this holds
    when hF maps the cubic to itself (h in A_5 and theta in F_p, or h outside A_5 and
    F(theta) the parameter of the swapped member)."""
    p = K.p
    B = twisted_basis(K, h)
    sums = []
    for v in B:
        sv = K.zero
        for q in range(6):
            sv = K.add(sv, v[q])
        assert K.is_prime_field(sv)
        sums.append(sv[0])
    ker = kernel_mod([sums], 6, p)
    assert len(ker) == 5
    Bp = []
    for kv in ker:
        vec = [K.zero] * 6
        for j in range(6):
            if kv[j]:
                vec = [K.add(vec[q], K.smul(kv[j], B[j][q])) for q in range(6)]
        Bp.append(vec)
    lin = [{tuple(1 if jj == j else 0 for jj in range(5)): Bp[j][q] for j in range(5)} for q in range(6)]
    poly = {}

    def acc(dct, scale):
        for e, cf in dct.items():
            poly[e] = K.add(poly.get(e, K.zero), K.mul(scale, cf))

    for q in range(6):
        acc(_lin_mul(K, _lin_mul(K, lin[q], lin[q]), lin[q]), K.one)
    for (i, j, k) in ORBIT_O:
        acc(_lin_mul(K, _lin_mul(K, lin[i], lin[j]), lin[k]), theta)
    lead = next(poly[e] for e in sorted(poly) if poly[e] != K.zero)
    il = K.inv(lead)
    coeffs = {}
    for e, cf in poly.items():
        cf = K.mul(cf, il)
        assert K.is_prime_field(cf), "twisted cubic not defined over F_p"
        if cf[0]:
            coeffs[e] = cf[0]
    return Bp, coeffs


def enumerate_lines(T, p):
    """All F_p-rational lines on the cubic {T(c,c,c) = 0} in P^4: through every F_p-point,
    every direction of the tangent hyperplane modulo the point.  Sorted RREF keys, #points."""
    pts = projective_points(5, p)
    on = []
    for lo in range(0, len(pts), 200000):
        chunk = pts[lo:lo + 200000]
        on.append(chunk[eval_cubic_T(T, chunk, p) == 0])
    on = np.concatenate(on)
    dirs = projective_points(3, p)
    lines = set()
    for Pt in on:
        grad = (np.einsum("abc,b,c->a", T, Pt, Pt)) % p
        Mp = (np.einsum("abc,a->bc", T, Pt)) % p
        ker = kernel_mod([list(map(int, grad))], 5, p)
        if len(ker) != 4:
            raise ValueError("singular F_p-point on the twisted cubic")
        comp, cur = [], [list(map(int, Pt))]
        for kv in ker:
            if len(rref_mod(cur + [kv], p)[0]) > len(cur):
                cur.append(kv)
                comp.append(kv)
        assert len(comp) == 3
        C = np.array(comp, dtype=np.int64)
        Q = (dirs @ C) % p
        quad = np.einsum("nb,bc,nc->n", Q, Mp, Q) % p
        cand = Q[quad == 0]
        if len(cand) == 0:
            continue
        cub = eval_cubic_T(T, cand, p)
        for Qv in cand[cub == 0]:
            lines.add(line_key(list(map(int, Pt)), list(map(int, Qv)), p))
    return sorted(lines), int(len(on))


def fixed_lines(p, make_marking, h):
    """Lines of the Fano surface of V_s fixed by hF, as pairs of spanning vectors over
    K = F_{p^N}, N = 2 ord h; also the marking in K."""
    K = GF(p, 2 * order(h))
    mk = make_marking(K)
    Bp, coeffs = twisted_cubic(K, mk.theta, h)
    keys, npts = enumerate_lines(sym_tensor(coeffs, p), p)
    lines = [lift_line(K, Bp, key) for key in keys]
    for V1, V2 in lines:
        for (c1, c2) in ((1, 0), (0, 1), (1, 1), (1, 2)):
            pt = [K.add(K.smul(c1, a), K.smul(c2, b)) for a, b in zip(V1, V2)]
            assert cubic_K(K, mk.theta, pt) == K.zero
        for V in (V1, V2):
            assert act(h, [K.frob(c) for c in V]) == V, "lifted vector not fixed by hF"
    return K, mk, lines, npts


# ----------------------------------------------------------------------------- edge maps
class Edge(EdgeEvaluator):
    """EdgeEvaluator of geometry.py with theta, k and Phi in K (not in F_p)."""

    def __init__(self, K, mk, sign=1):
        self.K, self.mk, self.sign = K, mk, sign
        self.R = Curve(K, mk.A, mk.B)
        self.half = K.inv(K.c(2))
        self.th = mk.theta
        self.th3 = K.add(mk.theta, K.c(3))
        self.th2 = K.sq(mk.theta)
        self.k2 = K.sq(mk.k)
        self.k3a = K.smul(sign, K.mul(K.mul(K.sq(mk.k), mk.k), mk.alpha))
        self.alpha = mk.alpha
        self.beta3 = K.mul(mk.beta, K.inv(K.c(3)))
        self.stats = {"direct": 0, "degenerate": 0}

    def _LyLw(self, a, b):
        K = self.K
        Ly = K.add(K.mul(self.th, a), K.mul(self.th3, b))
        Lw = K.neg(K.add(K.mul(self.th3, a), K.smul(3, b)))
        return Ly, Lw

    def f45(self, V1, V2):
        K, mk = self.K, self.mk
        c1, c2 = self._abxyw(V1), self._abxyw(V2)
        p1, p2 = c1[:3], c2[:3]
        minors = [K.sub(K.mul(p1[i], p2[j]), K.mul(p1[j], p2[i])) for (i, j) in ((0, 1), (0, 2), (1, 2))]
        if all(mm == K.zero for mm in minors):
            raise Degenerate("meets l0")
        Ly1, Lw1 = self._LyLw(c1[0], c1[1])
        Ly2, Lw2 = self._LyLw(c2[0], c2[1])
        A = K.sub(K.mul(Ly1, Lw1), K.mul(self.th2, K.sq(c1[2])))
        C = K.sub(K.mul(Ly2, Lw2), K.mul(self.th2, K.sq(c2[2])))
        Bq = K.sub(K.add(K.mul(Ly1, Lw2), K.mul(Ly2, Lw1)), K.smul(2, K.mul(self.th2, K.mul(c1[2], c2[2]))))
        disc = K.sub(K.sq(Bq), K.smul(4, K.mul(A, C)))
        if disc == K.zero:
            raise Degenerate("tangent to Q0")
        if A == K.zero and C == K.zero:
            roots = [(K.one, K.zero), (K.zero, K.one)]
        elif A == K.zero:
            roots = [(K.one, K.zero), (C, K.neg(Bq))]
        else:
            sq = K.sqrt(disc)
            inv2A = K.inv(K.smul(2, A))
            roots = [(K.mul(K.add(K.neg(Bq), sq), inv2A), K.one), (K.mul(K.sub(K.neg(Bq), sq), inv2A), K.one)]
        total = None
        for mu, nu in roots:
            a, b, x, y, w = [K.add(K.mul(mu, u1), K.mul(nu, u2)) for u1, u2 in zip(c1, c2)]
            Ly, Lw = self._LyLw(a, b)
            if Lw == K.zero:
                raise Degenerate("Q0 point with L_w = 0 (D at infinity)")
            il = K.inv(Lw)
            xn, yn, wn = K.mul(x, il), K.mul(y, il), K.mul(w, il)
            u = K.mul(self.th, xn)
            r = K.add(wn, K.mul(u, yn))
            u2 = K.sq(u)
            phi = K.add(K.mul(K.add(K.mul(K.add(K.mul(self.alpha, u2), mk.beta), u2), mk.gamma), u2), mk.delta)
            assert K.sq(r) == phi, "incidence point not on D"
            Pt = (K.mul(self.k2, K.add(K.mul(self.alpha, u2), self.beta3)), K.mul(self.k3a, r))
            assert self.R.on(Pt)
            total = self.R.add(total, Pt)
        return total


def frob_point(K, Pt):
    return None if Pt is None else (K.frob(Pt[0]), K.frob(Pt[1]))


def frob_line(K, L):
    return [[K.frob(c) for c in V] for V in L]


# ----------------------------------------------------------------------------- R(F_p) and chi
class Logs:
    """chi: G -> F_7 for the group G of F_p-points of y^2 = x^3 + A x + B; the same choices
    as CurveData of run.py (first point of full order, e = 1 mod 7 and 0 mod n/7)."""

    def __init__(self, p, A, B):
        self.p = p
        K = self.K = GF(p, 1)
        self.E = Curve(K, A, B)
        self.pts = [None] + [((x,), (y,)) for x in range(p) for y in range(p)
                             if (y * y - (x**3 + A * x + B)) % p == 0]
        self.n = n_ = len(self.pts)
        self.ok = n_ % 7 == 0 and n_ % 49 != 0
        if not self.ok:
            return
        aff = sorted(pt for pt in self.pts if pt is not None)
        primes = [q for q in range(2, n_ + 1) if n_ % q == 0 and all(q % r for r in range(2, q))]
        self.GR = next((Pt for Pt in aff if all(self.E.mul(n_ // q, Pt) is not None for q in primes)), None)
        assert self.GR is not None, "group not cyclic"
        self.e = next(e for e in range(n_) if e % 7 == 1 and e % (n_ // 7) == 0)
        self.T1 = self.E.mul(self.e, self.GR)

    def log(self, Pt):
        assert self.E.on(Pt)
        Q = self.E.mul(self.e, Pt)
        for c in range(7):
            if self.E.mul(c, self.T1) == Q:
                return c
        raise ValueError("log failed")


def to_fp(K, Pt):
    if Pt is None:
        return None
    assert K.is_prime_field(Pt[0]) and K.is_prime_field(Pt[1]), "point not F_p-rational"
    return ((Pt[0][0],), (Pt[1][0],))


def pt_json(Pt):
    return None if Pt is None else [Pt[0][0], Pt[1][0]]


# ----------------------------------------------------------------------------- Lefschetz
def lefschetz(g, a, p, odd):
    """Number of fixed points of gF on the Fano surface.  H^1 = W (x) H^1(R); for g in A_5 the
    map gF acts on it by g^{-1} (x) F_R^*, and for g in the odd coset by -g^{-1} (x) F_R^*
    (swap relation), so the odd case is the even formula with a replaced by -a."""
    c1, c2 = nfix(g) - 1, nfix(compose(g, g)) - 1
    if odd:
        a = -a
    return 1 - a * c1 + (a * a * c1 * c1 - c2 * (a * a - 2 * p)) // 2 - p * a * c1 + p * p


def extend(rep_logs, reps, group):
    """sigma_{k g k^-1, i} = sigma_{g, k^-1 i} - sigma_{g, k^-1 5} for k in A_5."""
    out, conflicts = {}, 0
    for nm, g in reps.items():
        src = list(rep_logs[nm]) + [0]
        for k in A5:
            ki = inverse(k)
            vec = [(src[ki[i]] - src[ki[5]]) % ELL for i in range(5)]
            c = conj(k, g)
            if c in out and out[c] != vec:
                conflicts += 1
            out.setdefault(c, vec)
    assert set(out) == set(group)
    return out, conflicts


# ----------------------------------------------------------------------------- checks on lines
def swap_relation(K, mk, ev, lines, g, sample):
    """f_ab(g F L) against +-F_R(f_{g^-1 a, g^-1 b}(L)) on lines L of S (any lines, here the
    first `sample` fixed lines of another element), for all ordered pairs (a, b).
    separating_pairs counts the pairs of tested instances (L, L') with the same (a, b), both
    satisfying the relation with sign -1, such that 120 (f(L) - f(L')) != O for
    f = f_{g^-1 a, g^-1 b}; one such pair excludes every multiplier other than -1 in
    conjugate.md, Lemma 1."""
    gi = inverse(g)
    plus = minus = tested = sep = 0
    first = {}
    for L in lines[:sample]:
        gFL = [act(g, V) for V in frob_line(K, L)]
        for a in range(6):
            for b in range(6):
                if a == b:
                    continue
                try:
                    lhs = ev.fij(a, b, gFL)
                    val = ev.fij(gi[a], gi[b], L)
                except Degenerate:
                    continue
                rhs = frob_point(K, val)
                tested += 1
                plus += lhs == rhs
                ok = lhs == ev.R.neg(rhs)
                minus += ok
                if ok:
                    if (a, b) in first:
                        diff = ev.R.add(val, ev.R.neg(first[(a, b)]))
                        sep += ev.R.mul(120, diff) is not None
                    else:
                        first[(a, b)] = val
    return {"tested": tested, "plus": plus, "minus": minus, "separating_pairs": sep}


def triangle_relation(ev, lines, sample):
    tested = bad = 0
    for L in lines[:sample]:
        for (i, j, k) in ((0, 1, 2), (1, 3, 5), (2, 4, 5), (0, 3, 4), (0, 1, 5), (2, 3, 4)):
            try:
                tot = ev.R.add(ev.R.add(ev.fij(i, j, L), ev.fij(j, k, L)), ev.fij(k, i, L))
            except Degenerate:
                continue
            tested += 1
            bad += tot is not None
    return {"tested": tested, "failures": bad}


def incidence_open(ev, lines):
    """Number of the given lines on which the recipe for f_45 is defined with both r != 0."""
    K = ev.K
    seen = []
    on = ev.R.on

    def record(Pt):
        seen.append(Pt)
        return on(Pt)

    ev.R.on = record
    count = 0
    for L in lines:
        del seen[:]
        try:
            ev.f45(L[0], L[1])
        except Degenerate:
            continue
        count += len(seen) == 2 and all(Pt[1] != K.zero for Pt in seen)
    ev.R.on = on
    return count


# ----------------------------------------------------------------------------- main
def run(mode, p, par, twist=False, neg=False, sample=6):
    odd = mode != "rational"
    group = ODD if odd else A5
    reps = {name(g): g for g in class_reps(group)}
    if odd:
        t = par % p
        assert pow(t, (p - 1) // 2, p) == p - 1, "T must be a non-square"
        make_marking = lambda K: marking_in(K, t, neg)
    else:
        t = par * par % p
        make_marking = lambda K: KMarking(K, K.c(par), t)
    A, B = root_curve_coeffs(t, p)
    a = p + 1 - (1 + sum(1 for x in range(p) for y in range(p) if (y * y - (x**3 + A * x + B)) % p == 0))
    out = {"mode": mode, "p": p, "t": t, "ell": ELL, "trace": a, "order_R": p + 1 - a,
           "order_twist": p + 1 + a, "classes": {}}
    if not odd:
        out["s"] = par % p
    with_chi = mode != "geometry"
    if twist:
        # twist model Y^2 = X^3 + A n^2 X + B n^3, (X, Y) = (n x, n^2 y / sqrt n), with
        # sqrt n = s / c0 and c0 the least root of c^2 = t / n in F_p (independent of the
        # choice of s in each field K, because the anti-trace changes sign with s)
        n = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) == p - 1)
        c0 = next(c for c in range(1, p) if (c * c * n - t) % p == 0)
        A, B = A * n * n % p, B * n**3 % p
    if with_chi:
        lg = Logs(p, A, B)
        assert lg.ok, "7 must divide the group order exactly once"
        out["chi"] = {"group": "twist" if twist else "R(F_p)", "order": lg.n, "curve": [A, B],
                      "T1": pt_json(lg.T1), "e": lg.e}
    rep_logs = {}
    for nm, g in reps.items():
        K, mk, lines, npts = fixed_lines(p, make_marking, g)
        ev = Edge(K, mk)
        row = {"cycle_type": cycle_type(g), "order": order(g), "field_degree": K.N,
               "fixed_lines": len(lines), "lefschetz": lefschetz(g, a, p, odd),
               "twist_points": npts}
        if "conditions" not in out:
            out["conditions"] = mk.conditions()
        sig = []
        for i in range(5):
            tot = None
            for L in lines:
                tot = ev.R.add(tot, ev.fi5(i, L))
            sig.append(tot)
        row["edge_eval_stats"] = dict(ev.stats)
        if odd:
            # sigma is a point over F_{p^2}; trace (or anti-trace) to F_p
            comb = []
            for Pt in sig:
                FPt = frob_point(K, Pt)
                assert frob_point(K, FPt) == Pt, "sigma not over F_{p^2}"
                comb.append(ev.R.add(Pt, ev.R.neg(FPt) if twist else FPt))
            row["sigma_in_R(F_p)"] = [frob_point(K, Pt) == Pt for Pt in sig]
            if twist:
                rt = K.div(mk.s, K.c(c0))
                assert K.sq(rt) == K.c(n)
                comb = [None if Pt is None else (K.smul(n, Pt[0]), K.smul(n * n, K.div(Pt[1], rt)))
                        for Pt in comb]
        else:
            comb = sig
        if with_chi:
            pts = [to_fp(K, Pt) for Pt in comb]
            row["points"] = [pt_json(Pt) for Pt in pts]
            row["log"] = [lg.log(Pt) for Pt in pts]
            rep_logs[nm] = row["log"]
        if odd:
            other = next(h for h in sorted(ODD) if h != g and h != inverse(g))
            row["swap_relation"] = dict(swap_relation(K, mk, ev, lines, other, sample), element=name(other))
        row["triangle_relation"] = triangle_relation(ev, lines, sample)
        row["incidence_open_lines"] = incidence_open(ev, lines)
        out["classes"][nm] = row
    if with_chi:
        allg, conflicts = extend(rep_logs, reps, group)
        S = System(p, group)
        b = S.b_vector(allg)
        lS, N = S.solve(b)
        out["system"] = {"equations": len(S.keys), "dim_L": S.dimL, "rank_m": S.rank(),
                         "D_in_span": N is not None, "consistent": lS is not None,
                         "l_S": lS, "D": S.Dvec, "conjugation_conflicts": conflicts,
                         "b_nonzero": sum(1 for v in b.values() if v)}
        out["N"] = N
        if lS is not None:
            out["D(l_S)"] = sum(x * y for x, y in zip(lS, S.Dvec)) % ELL
        out["theta_over_gamma2"] = None if N is None else N * pow(10, -1, ELL) % ELL
    return out


def main():
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    mode, p, par = args[0], int(args[1]), int(args[2])
    out = run(mode, p, par, twist="--twist" in sys.argv, neg="--neg" in sys.argv)
    json.dump(out, sys.stdout, indent=1, sort_keys=True)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
