#!/usr/bin/env python3
"""Enumerate the hF-fixed lines on the Fano surfaces of V_s over F_23 and sum the edge maps.

What is computed
----------------
For p = q = 23, markings s = 3 and s = -3 (t = s^2 = 9, theta = 6/(s-1)), the cubic threefold
V_s = {p3 + theta*g3 = 0} in P(H), H = {v in F^6 : sum v_i = 0}, with A5 = PSL_2(F_5) permuting
the six labels (label order = points inf, 0, 1, 4, 2, 3 of P^1(F_5)).  For each twisting class
h in {identity, h2 = 013254, h5 = 024153, h5p = 045231, h3 = 120534} the script

  1. builds the F_23-form of P(H) and V_s twisted by h (Galois descent): the 5-dimensional
     F_23-space of v in F_{q^n}^6 (n = order of h) with v_{h(i)} = v_i^q and sum v_i = 0, an
     F_23-basis b_0..b_4 of it, and the twisted cubic G(y) = (p3 + theta g3)(sum y_k b_k), whose
     coefficients are checked to lie in F_23;
  2. enumerates the F_23-lines of {G = 0} (= the hF-fixed lines of V_s) by the hyperplane method:
     every F_23-line meets Hyp = {y_0 = 0} in exactly one F_23-point P or lies in Hyp.  For every
     F_23-point P of {G = 0} in Hyp, every line through P not in Hyp is spanned by P and a
     unique Q with y_0(Q) = 1 and Q's coordinate at P's pivot equal to 0; it lies on {G = 0} iff
     G(Q) = G(Q+P) = G(Q-P) = 0 (a cubic vanishing at 4 distinct points of a line, p odd).
     Lines in Hyp are found from pairs P, R of surface points with G(P+R) = G(P-R) = 0 and
     deduplicated by reduced row echelon form.  G is tabulated on {y_0 = 0} and {y_0 = 1};
  3. evaluates the edge map f45 (the "recipe": projection from l0 = {a = b = x = 0}, the two
     intersection points with the conic Q0 = {L_y L_w = theta^2 x^2}, the points (u, r) on
     D_s : r^2 = Phi_s(u^2), the map rho_s to the root curve R_t, and the group-law sum) and the
     transported maps f_i5(L) = f45(g^{-1} L) (g in A5, g(4) = i, g(5) = 5), with the fallbacks
     -f_5i and f_ij + f_j5; every defined direct expression of f_i5 (two from f_i5, two negated
     from f_5i) is compared;
  4. sums sigma_{h,i} = sum_L f_i5(L), checks it is an F_23-point of R_9 : y^2 = x^3 + 21x + 12,
     and outputs chi(sigma) = c in Z/7 with 15*sigma = c*(5,14);
  5. for h = identity, counts F_23-lines in the incidence open (f45 recipe defined, both r != 0).

Comparison count convention: for each (L, i) with k defined direct expressions of f_i5(L),
k - 1 comparisons are made (each against the first); a mismatch is any disagreement.

Method
------
F_{q^n} (n in {1,2,3,5}) is F_23[X]/(f) with f = X^n + c1 X + c0 chosen so that f is irreducible
(Rabin test) and X is primitive (X^{N/r} != 1 for all primes r | N, N = q^n - 1); n = 1 uses
X - g with g a primitive root.  Elements are stored as discrete logarithms base X with Zech
logarithm tables (the table construction also checks that X visits every nonzero residue exactly
once).  F_{q^{2n}} = F_{q^n}[z]/(z^2 - X), X being a nonsquare; square roots of elements of
F_{q^n} are read from the parity of the logarithm and lie in F_{q^n} or F_{q^n} z.  All
arithmetic is exact.  Output: canonical JSON (sorted keys, indent 1) on stdout.
`--lines` writes instead the list of every fixed line with its five edge values f_i5(L) (format
in DATA_HEADER below), stored gzip-compressed as fixed-lines-data.txt.gz.
`--check` regenerates both in memory and compares byte-for-byte with fixed-lines.json and with
the decompressed fixed-lines-data.txt.gz next to this script.  Any internal inconsistency raises
and exits nonzero.

The only randomness is a generator with the fixed seed 20261206, used to choose points for
spot checks of the coordinate identities and of the evaluation tables; the enumeration itself is
exhaustive, and the output does not depend on the seed.

Python 3 standard library only.  Run as `python3 -I -B enumerate.py > fixed-lines.json`.
"""

import gzip
import json
import os
import random
import sys
from array import array

p = 23
q = 23


class Inconsistency(Exception):
    pass


def require(cond, msg):
    if not cond:
        raise Inconsistency(msg)


def inv_mod(a):
    a %= p
    require(a != 0, "inverse of zero mod p")
    return pow(a, p - 2, p)


# ---------------------------------------------------------------- polynomials over F_p (low -> high)

def ptrim(a):
    while a and a[-1] % p == 0:
        a.pop()
    return a


def pmod(a, f):
    a = ptrim([x % p for x in a])
    df = len(f) - 1
    li = inv_mod(f[-1])
    while a and len(a) - 1 >= df:
        c = a[-1] * li % p
        sh = len(a) - 1 - df
        for i in range(df + 1):
            a[sh + i] = (a[sh + i] - c * f[i]) % p
        ptrim(a)
    return a


def pmul(a, b):
    if not a or not b:
        return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
    return ptrim(r)


def ppowmod(a, e, f):
    r = [1]
    a = pmod(a, f)
    while e:
        if e & 1:
            r = pmod(pmul(r, a), f)
        a = pmod(pmul(a, a), f)
        e >>= 1
    return r


def psub(a, b):
    n = max(len(a), len(b))
    return ptrim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(n)])


def pgcd(a, b):
    a, b = ptrim(a[:]), ptrim(b[:])
    while b:
        a, b = b, pmod(a, b)
    return a


def prime_factors(m):
    out, d = [], 2
    while d * d <= m:
        if m % d == 0:
            out.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        out.append(m)
    return out


def is_prime(m):
    return m > 1 and prime_factors(m) == [m]


def find_modulus(n):
    N = q ** n - 1
    rs = prime_factors(N)
    if n == 1:
        for g in range(2, p):
            if all(pow(g, N // r, p) != 1 for r in rs):
                return [(-g) % p, 1]
        raise Inconsistency("no primitive root")
    require(is_prime(n), "degree must be prime for this irreducibility test")
    X = [0, 1]
    for c0 in range(1, p):
        for c1 in range(p):
            f = [c0, c1] + [0] * (n - 2) + [1]
            # Rabin test (n prime): X^{q^n} = X mod f and gcd(X^q - X, f) = 1
            if ppowmod(X, q ** n, f) != X:
                continue
            if len(pgcd(f, psub(ppowmod(X, q, f), X))) != 1:
                continue
            if all(ppowmod(X, N // r, f) != [1] for r in rs):
                return f
    raise Inconsistency("no primitive trinomial found")


# ---------------------------------------------------------------- F_{q^n} via Zech logarithms

class Field:
    """F_{q^n} with elements stored as logs base X (0..N-1); zero is the sentinel Z = N."""

    def __init__(self, n):
        self.n = n
        N = q ** n - 1
        self.N = N
        Z = N
        self.Z = Z
        f = find_modulus(n)
        self.modulus = f
        size = q ** n
        exp = array('i', [0]) * N
        log = array('i', [-1]) * size
        top_w = q ** (n - 1)
        red = [(i, q ** i, f[i]) for i in range(n) if f[i] % p]
        e = 1
        for k in range(N):
            if log[e] != -1:
                raise Inconsistency("X is not primitive / modulus not irreducible (repeat)")
            exp[k] = e
            log[e] = k
            top = e // top_w
            e = (e - top * top_w) * q
            if top:
                for i, pw, fi in red:
                    di = (e // pw) % q
                    e += (((di - top * fi) % q) - di) * pw
        require(e == 1, "X^N != 1")
        log[0] = Z
        zech = array('i', [0]) * N
        for k in range(N):
            ee = exp[k]
            d0 = ee % q
            zech[k] = log[ee - d0 + (d0 + 1) % q]
        self.exp, self.log, self.zech = exp, log, zech
        H = N // 2
        self.H = H
        self.prime_step = N // (q - 1)

        def add(a, b):
            if a == Z:
                return b
            if b == Z:
                return a
            d = b - a
            if d < 0:
                d += N
            zz = zech[d]
            if zz == Z:
                return Z
            r = a + zz
            if r >= N:
                r -= N
            return r

        def neg(a):
            if a == Z:
                return Z
            r = a + H
            if r >= N:
                r -= N
            return r

        def sub(a, b):
            return add(a, neg(b))

        def mul(a, b):
            if a == Z or b == Z:
                return Z
            r = a + b
            if r >= N:
                r -= N
            return r

        def inv(a):
            require(a != Z, "inverse of zero in F_{q^n}")
            return (N - a) % N

        self.add, self.neg, self.sub, self.mul, self.inv = add, neg, sub, mul, inv

    def from_int(self, c):
        return self.log[c % p]

    def in_prime(self, a):
        return a == self.Z or a % self.prime_step == 0

    def to_int(self, a):
        if a == self.Z:
            return 0
        e = self.exp[a]
        require(e < p, "element not in F_23")
        return e

    def pow(self, a, e):
        if a == self.Z:
            return self.Z if e else 0
        return (a * e) % self.N

    def frob(self, a):
        return self.pow(a, q)


_FIELDS = {}


def get_field(n):
    if n not in _FIELDS:
        _FIELDS[n] = Field(n)
    return _FIELDS[n]


# ---------------------------------------------------------------- F_{q^{2n}} = F[z]/(z^2 - X) and R_t

class Field2:
    def __init__(self, F):
        self.F = F
        Z, N = F.Z, F.N
        add, neg, mul, inv = F.add, F.neg, F.mul, F.inv
        require(1 % 2 == 1 and F.N % 2 == 0, "X must be a nonsquare")
        self.zero = (Z, Z)
        self.one = (0, Z)

        def tg(a):  # multiply by X (= z^2)
            if a == Z:
                return Z
            r = a + 1
            return r - N if r >= N else r

        def a2(x, y):
            return (add(x[0], y[0]), add(x[1], y[1]))

        def s2(x, y):
            return (add(x[0], neg(y[0])), add(x[1], neg(y[1])))

        def n2(x):
            return (neg(x[0]), neg(x[1]))

        def m2(x, y):
            return (add(mul(x[0], y[0]), tg(mul(x[1], y[1]))),
                    add(mul(x[0], y[1]), mul(x[1], y[0])))

        def sm(c, x):  # c in F_{q^n}
            return (mul(c, x[0]), mul(c, x[1]))

        def i2(x):
            den = add(mul(x[0], x[0]), neg(tg(mul(x[1], x[1]))))
            di = inv(den)
            return (mul(x[0], di), mul(neg(x[1]), di))

        def sqrt_base(d):  # square root in F_{q^{2n}} of d in F_{q^n}^*
            if d % 2 == 0:
                return (d // 2, Z)
            return (Z, (d - 1) // 2)

        self.a2, self.s2, self.n2, self.m2, self.sm, self.i2, self.sqrt_base = a2, s2, n2, m2, sm, i2, sqrt_base

    def emb(self, c):
        return (self.F.from_int(c), self.F.Z)


class Curve2:
    """y^2 = x^3 + A x + B over F_{q^{2n}}; points are None (infinity) or (X, Y)."""

    def __init__(self, K, A, B):
        self.K = K
        self.A = K.emb(A)
        self.B = K.emb(B)
        self.three = K.emb(3)
        self.two = K.emb(2)

    def on(self, P):
        if P is None:
            return True
        K = self.K
        x, y = P
        return K.m2(y, y) == K.a2(K.m2(K.a2(K.m2(x, x), self.A), x), self.B)

    def neg(self, P):
        return None if P is None else (P[0], self.K.n2(P[1]))

    def add(self, P, Q):
        if P is None:
            return Q
        if Q is None:
            return P
        K = self.K
        if P[0] == Q[0]:
            if P[1] == K.n2(Q[1]):
                return None
            lam = K.m2(K.a2(K.m2(self.three, K.m2(P[0], P[0])), self.A), K.i2(K.m2(self.two, P[1])))
        else:
            lam = K.m2(K.s2(Q[1], P[1]), K.i2(K.s2(Q[0], P[0])))
        x3 = K.s2(K.s2(K.m2(lam, lam), P[0]), Q[0])
        y3 = K.s2(K.m2(lam, K.s2(P[0], x3)), P[1])
        return (x3, y3)


# ---------------------------------------------------------------- small curve over F_23

def ec_add_p(P, Q, A):
    if P is None:
        return Q
    if Q is None:
        return P
    if P[0] == Q[0] and (P[1] + Q[1]) % p == 0:
        return None
    if P == Q:
        lam = (3 * P[0] * P[0] + A) * inv_mod(2 * P[1]) % p
    else:
        lam = (Q[1] - P[1]) * inv_mod(Q[0] - P[0]) % p
    x3 = (lam * lam - P[0] - Q[0]) % p
    return (x3, (lam * (P[0] - x3) - P[1]) % p)


def ec_mul_p(k, P, A):
    R = None
    for _ in range(k):
        R = ec_add_p(R, P, A)
    return R


# ---------------------------------------------------------------- A5 on labels

def build_A5():
    INF = 'inf'
    pts = [INF, 0, 1, 4, 2, 3]
    lab = {pt: i for i, pt in enumerate(pts)}

    def t1(z):
        return INF if z == INF else (z + 1) % 5

    def t2(z):
        if z == INF:
            return 0
        if z == 0:
            return INF
        return (-pow(z, 3, 5)) % 5  # -1/z, since z^{-1} = z^3 in F_5

    gens = [tuple(lab[t(pt)] for pt in pts) for t in (t1, t2)]
    ident = tuple(range(6))
    group = {ident}
    frontier = [ident]
    while frontier:
        new = []
        for g in frontier:
            for s in gens:
                h = tuple(s[g[i]] for i in range(6))
                if h not in group:
                    group.add(h)
                    new.append(h)
        frontier = new
    require(len(group) == 60, "A5 must have 60 elements")
    return sorted(group)


def perm_order(h):
    k, g = 1, h
    while g != tuple(range(6)):
        g = tuple(h[g[i]] for i in range(6))
        k += 1
    return k


def cycles(h):
    seen, out = set(), []
    for i in range(6):
        if i in seen:
            continue
        c, j = [], i
        while j not in seen:
            seen.add(j)
            c.append(j)
            j = h[j]
        out.append(c)
    return out


# ---------------------------------------------------------------- polynomial algebra for G

def poly_add_term(P, mon, c, F):
    P[mon] = F.add(P.get(mon, F.Z), c)


def poly_mul_lin(P, lin, F):
    """P: dict mon->coef (F logs); lin: list of 5 coefficients."""
    R = {}
    for mon, c in P.items():
        if c == F.Z:
            continue
        for k, lc in enumerate(lin):
            if lc == F.Z:
                continue
            m = list(mon)
            m[k] += 1
            poly_add_term(R, tuple(m), F.mul(c, lc), F)
    return R


def eval_table(poly, m):
    """poly over F_p in m variables (dict exponent tuple -> int); table indexed by sum y_i p^i."""
    if m == 0:
        return [poly.get((), 0) % p]
    parts = {}
    for mon, c in poly.items():
        sub = parts.setdefault(mon[-1], {})
        sub[mon[:-1]] = (sub.get(mon[:-1], 0) + c) % p
    tabs = [(e, eval_table(sub, m - 1)) for e, sub in sorted(parts.items())]
    M = p ** (m - 1)
    out = []
    for t in range(p):
        acc = [0] * M
        for e, tab in tabs:
            ce = pow(t, e, p)
            if ce:
                acc = [x + ce * y for x, y in zip(acc, tab)]
        out.extend(v % p for v in acc)
    return out


def eval_poly_p(poly, y):
    s = 0
    for mon, c in poly.items():
        t = c
        for yi, ei in zip(y, mon):
            t = t * pow(yi, ei, p)
        s += t
    return s % p


def rref(rows):
    rows = [list(r) for r in rows]
    nr, nc = len(rows), len(rows[0])
    piv_r = 0
    for c in range(nc):
        pr = None
        for r in range(piv_r, nr):
            if rows[r][c] % p:
                pr = r
                break
        if pr is None:
            continue
        rows[piv_r], rows[pr] = rows[pr], rows[piv_r]
        iv = inv_mod(rows[piv_r][c])
        rows[piv_r] = [x * iv % p for x in rows[piv_r]]
        for r in range(nr):
            if r != piv_r and rows[r][c] % p:
                fct = rows[r][c]
                rows[r] = [(x - fct * y) % p for x, y in zip(rows[r], rows[piv_r])]
        piv_r += 1
    return tuple(tuple(r) for r in rows)


# ---------------------------------------------------------------- marking data

def poly_p_mul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = (r[i + j] + x * y) % p
    return r


def poly_p_add(*ps):
    n = max(len(x) for x in ps)
    return [sum((x[i] if i < len(x) else 0) for x in ps) % p for i in range(n)]


def poly_p_scale(c, a):
    return [c * x % p for x in a]


def marking_data(s):
    theta = 6 * inv_mod(s - 1) % p
    t = s * s % p
    mu = (theta * theta + 3 * theta + 9) % p
    imu = inv_mod(mu)
    av = [(-theta - 3) * imu % p, -3 * imu % p]          # a(v) = (-3v - theta - 3)/mu
    bv = [theta * imu % p, (theta + 3) * imu % p]         # b(v) = ((theta+3)v + theta)/mu
    a2 = poly_p_mul(av, av)
    b2 = poly_p_mul(bv, bv)
    Pab = poly_p_add(
        poly_p_scale(theta, poly_p_add(poly_p_mul(a2, av), poly_p_mul(a2, bv),
                                       poly_p_scale(-2, poly_p_mul(av, b2)),
                                       poly_p_scale(-1, poly_p_mul(b2, bv)))),
        poly_p_scale(-3, poly_p_mul(poly_p_mul(av, bv), poly_p_add(av, bv))))
    lin = poly_p_add(poly_p_scale(3, av), poly_p_scale(-theta, bv))
    second = poly_p_mul(lin, [0, inv_mod(theta * theta)])
    Phi = poly_p_add(poly_p_scale(-1, Pab), poly_p_scale(-1, second))
    Phi = (Phi + [0] * 4)[:4]
    delta, gamma, beta, alpha = Phi
    d = (t - 5) % p
    A = (-27 * d * d * (t + 3) * (t + 27)) % p
    B = (54 * d ** 3 * (t + 27) * (t * t + 18 * t - 27)) % p
    k = 18 * (t + 3) * inv_mod(s - 1) % p
    return dict(s=s, theta=theta, t=t, mu=mu, alpha=alpha, beta=beta, gamma=gamma, delta=delta,
                A=A, B=B, k=k)


def P_ab(theta, a, b):
    return (theta * (a ** 3 + a * a * b - 2 * a * b * b - b ** 3) - 3 * a * b * (a + b)) % p


def cubic_p(v, theta, O):
    p3 = sum(x ** 3 for x in v)
    g3 = 0
    for tau in O:
        pr = 1
        for i in tau:
            pr *= v[i]
        g3 += pr
    return (p3 + theta * g3) % p


def self_check_identity(md, O, rng):
    theta = md['theta']
    i2 = inv_mod(2)
    for _ in range(400):
        v = [rng.randrange(p) for _ in range(5)]
        v.append((-sum(v)) % p)
        a = (v[0] + v[1]) * i2 % p
        x = (v[0] - v[1]) * i2 % p
        b = (v[2] + v[3]) * i2 % p
        y = (v[2] - v[3]) * i2 % p
        w = (v[4] - v[5]) * i2 % p
        require((v[4] + v[5]) % p == (-2 * (a + b)) % p, "coordinate change inconsistent")
        Ly = (theta * a + (theta + 3) * b) % p
        Lw = (-(theta + 3) * a - 3 * b) % p
        lhs = cubic_p(v, theta, O) * i2 % p
        rhs = (P_ab(theta, a, b) + (3 * a - theta * b) * x * x + Ly * y * y
               + 2 * theta * x * y * w + Lw * w * w) % p
        require(lhs == rhs, "identity (p3+theta g3)/2 = ... fails")
    return 400


def check_rho_small(md):
    """rho_s maps every F_23-point of D_s to R_t."""
    al, be, ga, de, k, A, B = (md[x] for x in ('alpha', 'beta', 'gamma', 'delta', 'k', 'A', 'B'))
    i3 = inv_mod(3)
    cnt = 0
    for u in range(p):
        v = u * u % p
        ph = (((al * v + be) * v + ga) * v + de) % p
        for r in range(p):
            if r * r % p == ph:
                X = k * k * (al * u * u + be * i3) % p
                Y = k ** 3 * al * r % p
                require((Y * Y - X ** 3 - A * X - B) % p == 0, "rho_s does not map D_s to R_t")
                cnt += 1
    return cnt


# ---------------------------------------------------------------- the main per-(s,h) computation

def twisted_basis(F, h):
    """F_23-basis b_0..b_4 (vectors of 6 logs in F_{q^n}) of {v : v_{h(i)} = v_i^q, sum v = 0}."""
    n = F.n
    Z, N = F.Z, F.N
    basis6 = []
    for cyc in cycles(h):
        c = len(cyc)
        require(c == 1 or c == n, "cycle length must be 1 or n")
        for j in range(c):
            v = [Z] * 6
            base = j  # log of X^j
            for m, idx in enumerate(cyc):
                v[idx] = (base * pow(q, m, N)) % N if base else 0
            # check v_{h(i)} = v_i^q
            for i in range(6):
                require(v[h[i]] == F.frob(v[i]), "twisted vector fails descent condition")
            basis6.append(v)
    require(len(basis6) == 6, "twisted 6-space basis size")
    sums = []
    for v in basis6:
        sm = Z
        for x in v:
            sm = F.add(sm, x)
        require(F.in_prime(sm), "coordinate sum not in F_23")
        sums.append(F.to_int(sm))
    piv = next(i for i, sv in enumerate(sums) if sv)
    out = []
    for kk in range(6):
        if kk == piv:
            continue
        c = (-sums[kk] * inv_mod(sums[piv])) % p
        cl = F.from_int(c)
        out.append([F.add(basis6[kk][i], F.mul(cl, basis6[piv][i])) for i in range(6)])
    for v in out:
        sm = Z
        for x in v:
            sm = F.add(sm, x)
        require(sm == Z, "basis vector not in H")
    # F_23-linear independence: check via the F_23-coordinates (digits) of all entries
    mat = []
    for v in out:
        row = []
        for x in v:
            e = 0 if x == Z else F.exp[x]
            for _ in range(n):
                row.append(e % q)
                e //= q
        mat.append(row)
    rk = sum(1 for r in rref(mat) if any(r))
    require(rk == 5, "twisted basis not independent")
    return out


def twisted_cubic(F, b, theta, O):
    Z = F.Z
    lin = [[b[k][i] for k in range(5)] for i in range(6)]  # v_i as linear form in y
    one = {(0, 0, 0, 0, 0): 0}
    total = {}
    for i in range(6):
        P = poly_mul_lin(poly_mul_lin(poly_mul_lin(one, lin[i], F), lin[i], F), lin[i], F)
        for mon, c in P.items():
            poly_add_term(total, mon, c, F)
    th = F.from_int(theta)
    for tau in O:
        i, j, l = sorted(tau)
        P = poly_mul_lin(poly_mul_lin(poly_mul_lin(one, lin[i], F), lin[j], F), lin[l], F)
        for mon, c in P.items():
            poly_add_term(total, mon, F.mul(th, c), F)
    G = {}
    for mon, c in total.items():
        require(F.in_prime(c), "twisted cubic coefficient not in F_23")
        cc = F.to_int(c)
        if cc:
            G[mon] = cc
    return G


def idx4(y):
    return y[0] + p * y[1] + p * p * y[2] + p * p * p * y[3]


def enumerate_lines(G, rng):
    """F_23-lines on {G = 0} in P^4 via the hyperplane {y0 = 0}."""
    G0 = {mon[1:]: c for mon, c in G.items() if mon[0] == 0}
    G1 = {}
    for mon, c in G.items():
        G1[mon[1:]] = (G1.get(mon[1:], 0) + c) % p
    T0 = bytes(eval_table(G0, 4))
    T1 = bytes(eval_table(G1, 4))
    # spot-check the tables against direct evaluation
    for _ in range(200):
        y = [rng.randrange(p) for _ in range(4)]
        require(T0[idx4(y)] == eval_poly_p(G, [0] + y), "table T0 wrong")
        require(T1[idx4(y)] == eval_poly_p(G, [1] + y), "table T1 wrong")
    digits = [(i % p, (i // p) % p, (i // (p * p)) % p, i // (p ** 3)) for i in range(p ** 4)]
    # surface points in Hyp, normalized (first nonzero of y1..y4 equal to 1)
    S = []
    for i in range(1, p ** 4):
        dg = digits[i]
        j = next(jj for jj in range(4) if dg[jj])
        if dg[j] == 1 and T0[i] == 0:
            S.append((dg, j))
    Zq = [[], [], [], []]
    for i in range(p ** 4):
        if T1[i] == 0:
            dg = digits[i]
            for j in range(4):
                if dg[j] == 0:
                    Zq[j].append(dg)
    lines = []
    n_out = 0
    for P, j in S:
        p0, p1, p2, p3 = P
        for Q in Zq[j]:
            q0, q1, q2, q3 = Q
            ip = ((q0 + p0) % p) + p * ((q1 + p1) % p) + p * p * ((q2 + p2) % p) + p ** 3 * ((q3 + p3) % p)
            if T1[ip]:
                continue
            im = ((q0 - p0) % p) + p * ((q1 - p1) % p) + p * p * ((q2 - p2) % p) + p ** 3 * ((q3 - p3) % p)
            if T1[im]:
                continue
            lines.append(((0,) + P, (1,) + Q))
            n_out += 1
    hyp = set()
    for a in range(len(S)):
        P = S[a][0]
        for c in range(a + 1, len(S)):
            R = S[c][0]
            if T0[idx4([(x + y) % p for x, y in zip(P, R)])]:
                continue
            if T0[idx4([(x - y) % p for x, y in zip(P, R)])]:
                continue
            hyp.add(rref([P, R]))
    for r in sorted(hyp):
        lines.append(((0,) + r[0], (0,) + r[1]))
    # verify every line lies on G (all 24 points) via the tables / direct evaluation
    for P, Q in lines:
        for lam in range(p):
            pt = [(x * lam + y) % p for x, y in zip(P, Q)]
            val = T1[idx4(pt[1:])] if pt[0] == 1 else (T0[idx4(pt[1:])] if pt[0] == 0 else eval_poly_p(G, pt))
            require(val == 0, "listed line not on cubic")
        require(eval_poly_p(G, P) == 0, "listed line not on cubic")
    return lines, n_out, len(hyp), len(S)


def make_recipe(F, K, E, md):
    Z = F.Z
    add, neg, mul, sub = F.add, F.neg, F.mul, F.sub
    a2, s2, m2, sm, i2, sqrt_base = K.a2, K.s2, K.m2, K.sm, K.i2, K.sqrt_base
    theta = md['theta']
    th = F.from_int(theta)
    th2 = F.from_int(theta * theta)
    two = F.from_int(2)
    cYa, cYb = F.from_int(theta), F.from_int(theta + 3)
    cWa, cWb = F.from_int(-(theta + 3)), F.from_int(-3)
    al = F.from_int(md['alpha'])
    be, ga, de = K.emb(md['beta']), K.emb(md['gamma']), K.emb(md['delta'])
    al2 = (al, Z)
    k = md['k']
    k2 = F.from_int(k * k)
    k3al = F.from_int(k ** 3 * md['alpha'])
    be3 = K.emb(md['beta'] * inv_mod(3))
    th_2 = (th, Z)

    def coords(v):
        return (add(v[0], v[1]), add(v[2], v[3]), sub(v[0], v[1]), sub(v[2], v[3]), sub(v[4], v[5]))

    def recipe(A, B):
        """Returns None if undefined, else (point on R_t, (r1, r2))."""
        aA, bA, xA, yA, wA = coords(A)
        aB, bB, xB, yB, wB = coords(B)
        if (sub(mul(aA, bB), mul(bA, aB)) == Z and sub(mul(aA, xB), mul(xA, aB)) == Z
                and sub(mul(bA, xB), mul(xA, bB)) == Z):
            return None  # meets l0
        LyA = add(mul(cYa, aA), mul(cYb, bA))
        LyB = add(mul(cYa, aB), mul(cYb, bB))
        LwA = add(mul(cWa, aA), mul(cWb, bA))
        LwB = add(mul(cWa, aB), mul(cWb, bB))
        cll = sub(mul(LyA, LwA), mul(th2, mul(xA, xA)))
        cmm = sub(mul(LyB, LwB), mul(th2, mul(xB, xB)))
        clm = sub(add(mul(LyA, LwB), mul(LyB, LwA)), mul(two, mul(th2, mul(xA, xB))))
        D = sub(mul(clm, clm), mul(F.from_int(4), mul(cll, cmm)))
        if D == Z:
            return None
        if cll != Z:
            sq = sqrt_base(D)
            mcl = (neg(clm), Z)
            mu = (mul(two, cll), Z)
            roots = [(a2(mcl, sq), mu), (s2(mcl, sq), mu)]
        else:
            roots = [((0, Z), (Z, Z)), ((neg(cmm), Z), (clm, Z))]
        pts, rs = [], []
        for lam, mu in roots:
            Lw = a2(sm(LwA, lam), sm(LwB, mu))
            if Lw == (Z, Z):
                return None
            iL = i2(Lw)
            x = m2(a2(sm(xA, lam), sm(xB, mu)), iL)
            y = m2(a2(sm(yA, lam), sm(yB, mu)), iL)
            w = m2(a2(sm(wA, lam), sm(wB, mu)), iL)
            # sanity: point on Q0 (L_w = 1 so L_y = theta^2 x^2)
            Ly = m2(a2(sm(LyA, lam), sm(LyB, mu)), iL)
            require(Ly == sm(th2, m2(x, x)), "intersection point not on Q0")
            u = sm(th, x)
            r = a2(w, m2(u, y))
            uu = m2(u, u)
            ph = a2(m2(a2(m2(a2(sm(al, uu), be), uu), ga), uu), de)
            require(m2(r, r) == ph, "(u, r) not on D_s")
            X = sm(k2, a2(sm(al, uu), be3))
            Y = sm(k3al, r)
            P = (X, Y)
            require(E.on(P), "rho_s(u, r) not on R_t")
            pts.append(P)
            rs.append(r)
        return E.add(pts[0], pts[1]), rs

    return recipe


def run_case(md, hname, h, A5, O, rng, incidence=False):
    n = perm_order(h)
    F = get_field(n)
    K = Field2(F)
    E = Curve2(K, md['A'], md['B'])
    b = twisted_basis(F, h)
    G = twisted_cubic(F, b, md['theta'], O)
    lines, n_out, n_hyp, n_surf = enumerate_lines(G, rng)
    recipe = make_recipe(F, K, E, md)
    gpairs = {}
    for g in A5:
        gpairs.setdefault((g[4], g[5]), []).append(g)
    for key, gl in gpairs.items():
        require(len(gl) == 2, "two g per ordered pair")
    sigma = [None] * 5
    records = []

    def enc_elt(a):
        return 0 if a == F.Z else F.exp[a]

    def enc_pt(P):
        if P is None:
            return "O"
        require(P[0][1] == F.Z and P[1][1] == F.Z, "edge value not over F_{q^n}")
        return "%d,%d" % (enc_elt(P[0][0]), enc_elt(P[1][0]))

    routes = {"direct_f_i5": 0, "negated_f_5i": 0, "chain_f_ij_plus_f_j5": 0}
    comparisons = 0
    mismatches = 0
    inc_open = 0
    Z = F.Z
    for P, Q in lines:
        V1 = [Z] * 6
        V2 = [Z] * 6
        for kk in range(5):
            c1, c2 = F.from_int(P[kk]), F.from_int(Q[kk])
            for i in range(6):
                V1[i] = F.add(V1[i], F.mul(c1, b[kk][i]))
                V2[i] = F.add(V2[i], F.mul(c2, b[kk][i]))
        cache = {}

        def f45g(g):
            if g not in cache:
                A = [V1[g[j]] for j in range(6)]
                B = [V2[g[j]] for j in range(6)]
                cache[g] = recipe(A, B)
            return cache[g]

        if incidence:
            res = f45g(tuple(range(6)))
            if res is not None and all(r != (Z, Z) for r in res[1]):
                inc_open += 1

        def direct(i, j):
            pos = [f45g(g)[0] for g in gpairs[(i, j)] if f45g(g) is not None]
            ng = [E.neg(f45g(g)[0]) for g in gpairs[(j, i)] if f45g(g) is not None]
            return pos, ng

        line_vals, line_routes = [], ""
        for i in range(5):
            pos, ng = direct(i, 5)
            vals = pos + ng
            if vals:
                comparisons += len(vals) - 1
                mismatches += sum(1 for v in vals[1:] if v != vals[0])
            if pos:
                val = pos[0]
                routes["direct_f_i5"] += 1
                line_routes += "d"
            elif ng:
                val = ng[0]
                routes["negated_f_5i"] += 1
                line_routes += "n"
            else:
                val = "undef"
                for j in range(6):
                    if j in (i, 5):
                        continue
                    p1, n1 = direct(i, j)
                    p2, n2 = direct(j, 5)
                    v1 = (p1 + n1)
                    v2 = (p2 + n2)
                    if v1 and v2:
                        val = E.add(v1[0], v2[0])
                        break
                require(val != "undef", "f_i5 undefined by every route")
                routes["chain_f_ij_plus_f_j5"] += 1
                line_routes += "c"
            sigma[i] = E.add(sigma[i], val)
            line_vals.append(enc_pt(val))
        records.append("%s %s %s %s" % (",".join(map(str, P)), ",".join(map(str, Q)),
                                        " ".join(line_vals), line_routes))
    # rationality and chi
    A = md['A']
    G7 = (5, 14)
    chis, sig_out = [], []
    for i in range(5):
        S = sigma[i]
        if S is None:
            Sp = None
        else:
            require(S[0][1] == Z and S[1][1] == Z, "sigma not over F_{q^n}")
            require(F.in_prime(S[0][0]) and F.in_prime(S[1][0]), "sigma not F_23-rational")
            Sp = (F.to_int(S[0][0]), F.to_int(S[1][0]))
            require((Sp[1] ** 2 - Sp[0] ** 3 - A * Sp[0] - md['B']) % p == 0, "sigma not on R_t")
        T = ec_mul_p(15, Sp, A)
        c = [cc for cc in range(7) if ec_mul_p(cc, G7, A) == T]
        require(len(c) == 1, "15*sigma not in <(5,14)>")
        chis.append(c[0])
        sig_out.append(None if Sp is None else list(Sp))
    out = {
        "h": hname, "h_one_line": "".join(str(x) for x in h), "order": n,
        "fixed_lines": len(lines), "lines_meeting_hyperplane_in_a_point": n_out,
        "lines_in_hyperplane": n_hyp, "hyperplane_section_points": n_surf,
        "chi": chis, "sigma": sig_out, "routes": routes,
        "comparisons": comparisons, "mismatches": mismatches,
        "field_modulus_low_to_high": F.modulus,
        "twisted_cubic_monomials": len(G),
    }
    require(mismatches == 0, "direct expressions for f_i5 disagree (%d mismatches)" % mismatches)
    block = ["case s=%d h=%s n=%d modulus=%s lines=%d" % (
        md['s'], out["h_one_line"], n, ",".join(map(str, F.modulus)), len(lines))]
    for k in range(5):
        block.append("basis " + ",".join(str(enc_elt(x)) for x in b[k]))
    block.extend(records)
    block.append("sigma " + " ".join("O" if S is None else "%d,%d" % tuple(S) for S in sig_out)
                 + " chi " + ",".join(map(str, chis)))
    return out, inc_open, "\n".join(block) + "\n"


EXPECTED_COUNTS = {"identity": 375, "h2": 555, "h5": 530, "h5p": 530, "h3": 588}
CLASSES = [("identity", "012345"), ("h2", "013254"), ("h5", "024153"), ("h5p", "045231"), ("h3", "120534")]


def compute():
    rng = random.Random(20261206)
    A5 = build_A5()
    A5set = set(A5)
    O = sorted({tuple(sorted(g[i] for i in (0, 1, 2))) for g in A5})
    require(len(O) == 10, "orbit of {0,1,2} must have 10 triples")
    warnings = []
    result = {"p": p, "q": q, "A5_order": len(A5), "orbit_O": [list(t) for t in O], "markings": []}
    # R_9 anchors
    md0 = marking_data(3)
    require((md0['A'], md0['B']) == (21, 12), "R_9 is not y^2 = x^3 + 21x + 12")
    npts = 1 + sum(1 for x in range(p) for y in range(p) if (y * y - x ** 3 - 21 * x - 12) % p == 0)
    require(npts == 21, "#R_9(F_23) != 21")
    require((14 * 14 - 5 ** 3 - 21 * 5 - 12) % p == 0, "(5,14) not on R_9")
    require(ec_mul_p(7, (5, 14), 21) is None and ec_mul_p(1, (5, 14), 21) is not None,
            "(5,14) does not have order 7")
    result["R9_points_over_F23"] = npts
    data = [DATA_HEADER]
    expected_phi = {3: [2, 12, 6, 21], -3: [15, 1, 2, 8]}
    expected_theta = {3: 3, -3: 10}
    for s in (3, -3):
        md = marking_data(s)
        phi = [md['delta'], md['gamma'], md['beta'], md['alpha']]
        mrec = {
            "s": s, "t": md['t'], "theta": md['theta'], "mu": md['mu'], "k": md['k'],
            "Phi_low_to_high": phi, "R_t": {"A": md['A'], "B": md['B']},
            "theta_matches_expected": md['theta'] == expected_theta[s],
            "Phi_matches_expected": phi == expected_phi[s],
            "identity_self_checks": self_check_identity(md, O, rng),
            "D_s_F23_points_checked_under_rho": check_rho_small(md),
            "cases": [],
        }
        if not mrec["theta_matches_expected"]:
            warnings.append("theta mismatch at s=%d" % s)
        if not mrec["Phi_matches_expected"]:
            warnings.append("Phi mismatch at s=%d" % s)
        for hname, ol in CLASSES:
            h = tuple(int(ch) for ch in ol)
            require(h in A5set, "h not in A5: " + ol)
            case, inc, block = run_case(md, hname, h, A5, O, rng, incidence=(hname == "identity"))
            data.append(block)
            case["expected_fixed_lines"] = EXPECTED_COUNTS[hname]
            case["count_matches_expected"] = case["fixed_lines"] == EXPECTED_COUNTS[hname]
            if not case["count_matches_expected"]:
                warnings.append("count mismatch s=%d h=%s: %d" % (s, hname, case["fixed_lines"]))
            if hname == "identity":
                mrec["incidence_open_lines_identity"] = inc
            mrec["cases"].append(case)
            print("s=%d h=%s lines=%d chi=%s" % (s, hname, case["fixed_lines"], case["chi"]),
                  file=sys.stderr)
        result["markings"].append(mrec)
    result["warnings"] = warnings
    for wmsg in warnings:
        print("WARNING: " + wmsg, file=sys.stderr)
    return json.dumps(result, sort_keys=True, indent=1) + "\n", "".join(data)


DATA_HEADER = """\
# Fixed lines of hF on the Fano surfaces S_s over F_23 (s = 3, -3, t = 9) with their edge values.
# Generated by enumerate.py (python3 -I -B enumerate.py --lines | gzip -n -9); checked by
# enumerate.py --check, which regenerates this text and compares it with the decompressed file.
# Conventions are those of enumerate.py and of the appendix on local classes.
#
# Field elements.  F_{23^n} = F_23[X]/(modulus), modulus listed low to high; an element
# c_0 + c_1 X + ... + c_{n-1} X^{n-1} is written as the integer c_0 + 23 c_1 + ... + 23^{n-1} c_{n-1}.
#
# Blocks.  "case s=S h=H n=N modulus=M lines=K" opens the block of the class representative h
# (one-line form: images of the labels 0..5; labels = points inf,0,1,4,2,3 of P^1(F_5)), of
# order n.  The next five lines "basis ..." give b_0..b_4, each a vector of six elements of
# F_{23^n} (coordinates v_0..v_5 of F^6): an F_23-basis of {v : sum v_i = 0, v_{h(i)} = v_i^23}.
# A point y in F_23^5 stands for sum_k y_k b_k, and the F_23-lines of the twisted cubic in these
# coordinates are exactly the lines of V_s = {p3 + theta g3 = 0} fixed by hF (Galois descent).
# Then K records, one per fixed line L:
#     P Q  f_05 f_15 f_25 f_35 f_45  routes
# P, Q in F_23^5 (comma separated) span L in the twisted coordinates; f_i5 = f_i5(L) in R_9 is
# "x,y" (elements of F_{23^n}) or "O"; routes has one letter per i: d = f_45(g^{-1}L) with
# g in A5, g(4) = i, g(5) = 5 (the first g for which the recipe is defined); n = -f_45(g^{-1}L)
# with g(4) = 5, g(5) = i; c = f_ij(L) + f_j5(L) for the first label j with both defined.
# R_9 : y^2 = x^3 + 21x + 12 over F_23.  The block ends with "sigma" (the five sums over the
# lines, points of R_9(F_23)) and "chi" (chi(sigma_{h,i}), with chi(Q) = c when 15Q = c(5,14)).
"""


def main():
    args = sys.argv[1:]
    check = "--check" in args
    try:
        text, data = compute()
    except Inconsistency as exc:
        print("INCONSISTENCY: %s" % exc, file=sys.stderr)
        sys.exit(2)
    if check:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "fixed-lines.json"), "rb") as fh:
            tracked = fh.read()
        if tracked != text.encode():
            print("CHECK FAILED: regenerated output differs from fixed-lines.json", file=sys.stderr)
            sys.exit(1)
        with gzip.open(os.path.join(here, "fixed-lines-data.txt.gz"), "rb") as fh:
            tracked = fh.read()
        if tracked != data.encode():
            print("CHECK FAILED: regenerated line data differ from fixed-lines-data.txt.gz",
                  file=sys.stderr)
            sys.exit(1)
        print("CHECK OK", file=sys.stderr)
        return
    sys.stdout.write(data if "--lines" in args else text)


if __name__ == "__main__":
    main()
