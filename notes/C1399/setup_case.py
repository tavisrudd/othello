#!/usr/bin/env python3
"""Generate exact finite-field & twisted-cubic setup files for fano_enum.c.

Supports:
  - p=23, d0=1 (control reproducing detector-23 at s in {3, 20, 9, 14})
  - p=43, d0=2 (target period-one detector over F_{43^2} = F_43[s]/(s^2 - 8) at +s and -s)
"""
import argparse
import json
import sys
from itertools import permutations
from pathlib import Path

# Reuse exact A5 table and ORBIT_O from detector-23
DET23_DIR = Path(__file__).resolve().parents[2] / "papers/sym5-griffiths-tower/verification/detector-23"
sys.path.insert(0, str(DET23_DIR))
from a5 import A5, IDENT, ORBIT_O, compose, from_oneline, inverse, order  # noqa: E402

REPS = {
    "1": IDENT,
    "h2": from_oneline("013254"),
    "h5": from_oneline("024153"),
    "h5p": from_oneline("045231"),
    "h3": from_oneline("120534"),
}


class Fq:
    """Base field F_q with q = p^d0 (d0 in {1, 2}).
    For d0=1: elements are ints 0..p-1.
    For d0=2: F_p[s]/(s^2 - nonres), elements encoded as c0 + p*c1 in 0..p^2-1.
    """

    def __init__(self, p, d0, nonres=0):
        self.p = p
        self.d0 = d0
        self.nonres = nonres % p
        self.q = p ** d0
        if d0 == 2:
            assert pow(self.nonres, (p - 1) // 2, p) == p - 1, "nonres must be nonsquare"
        self.zero = 0
        self.one = 1

    def c(self, v):
        return v % self.p

    def from_pair(self, c0, c1):
        assert self.d0 == 2
        return (c0 % self.p) + self.p * (c1 % self.p)

    def to_pair(self, x):
        if self.d0 == 1:
            return (x, 0)
        return (x % self.p, x // self.p)

    def add(self, a, b):
        if self.d0 == 1:
            return (a + b) % self.p
        a0, a1 = a % self.p, a // self.p
        b0, b1 = b % self.p, b // self.p
        return ((a0 + b0) % self.p) + self.p * ((a1 + b1) % self.p)

    def sub(self, a, b):
        if self.d0 == 1:
            return (a - b) % self.p
        a0, a1 = a % self.p, a // self.p
        b0, b1 = b % self.p, b // self.p
        return ((a0 - b0) % self.p) + self.p * ((a1 - b1) % self.p)

    def neg(self, a):
        return self.sub(0, a)

    def mul(self, a, b):
        if self.d0 == 1:
            return (a * b) % self.p
        a0, a1 = a % self.p, a // self.p
        b0, b1 = b % self.p, b // self.p
        r0 = (a0 * b0 + self.nonres * a1 * b1) % self.p
        r1 = (a0 * b1 + a1 * b0) % self.p
        return r0 + self.p * r1

    def smul(self, k, a):
        return self.mul(k % self.p, a)

    def inv(self, a):
        assert a != 0, "zero inverse in Fq"
        if self.d0 == 1:
            return pow(a, -1, self.p)
        a0, a1 = a % self.p, a // self.p
        nrm = (a0 * a0 - self.nonres * a1 * a1) % self.p
        inrm = pow(nrm, -1, self.p)
        return ((a0 * inrm) % self.p) + self.p * ((-a1 * inrm) % self.p)

    def div(self, a, b):
        return self.mul(a, self.inv(b))

    def pow(self, a, e):
        res = self.one
        base = a
        while e > 0:
            if e & 1:
                res = self.mul(res, base)
            base = self.mul(base, base)
            e >>= 1
        return res

    def find_primitive(self):
        # Factor q - 1
        n = self.q - 1
        primes = []
        t = n
        d = 2
        while d * d <= t:
            if t % d == 0:
                primes.append(d)
                while t % d == 0:
                    t //= d
            d += 1
        if t > 1:
            primes.append(t)
        for g in range(2, self.q):
            if all(self.pow(g, n // pr) != self.one for pr in primes):
                return g
        raise RuntimeError("no primitive element")


def poly_mul_fq(F, a, b):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    out[i + j] = F.add(out[i + j], F.mul(ai, bj))
    while out and out[-1] == 0:
        out.pop()
    return out


def poly_mod_fq(F, a, mod):
    r = list(a)
    while r and r[-1] == 0:
        r.pop()
    dm = len(mod) - 1
    inv_lc = F.inv(mod[-1])
    while len(r) - 1 >= dm:
        lead = F.mul(r[-1], inv_lc)
        shift = len(r) - 1 - dm
        for i in range(dm + 1):
            r[shift + i] = F.sub(r[shift + i], F.mul(lead, mod[i]))
        while r and r[-1] == 0:
            r.pop()
    return r


def poly_gcd_fq(F, a, b):
    while b:
        a, b = b, poly_mod_fq(F, a, b)
    if a:
        inv_lc = F.inv(a[-1])
        a = [F.mul(c, inv_lc) for c in a]
    return a


def poly_powmod_fq(F, base, exp, mod):
    res = [F.one]
    b = poly_mod_fq(F, base, mod)
    while exp > 0:
        if exp & 1:
            res = poly_mod_fq(F, poly_mul_fq(F, res, b), mod)
        b = poly_mod_fq(F, poly_mul_fq(F, b, b), mod)
        exp >>= 1
    return res


def is_irred_fq(F, mod):
    n = len(mod) - 1
    if n == 1:
        return True
    # Check gcd(x^{q^k} - x, mod) == 1 for 1 <= k <= n//2, and x^{q^n} == x mod mod
    x = [0, F.one]
    cur = x
    for k in range(1, n + 1):
        cur = poly_powmod_fq(F, cur, F.q, mod)
        diff = list(cur)
        while len(diff) < 2:
            diff.append(0)
        diff[1] = F.sub(diff[1], F.one)
        while diff and diff[-1] == 0:
            diff.pop()
        if k < n:
            if k <= n // 2:
                g = poly_gcd_fq(F, diff, mod)
                if len(g) > 1:
                    return False
        else:
            if diff:
                return False
    return True


def find_irred_poly(F, n):
    if n == 1:
        return [0, 1]
    # Try binomial t^n + c0 first (fastest reduction!)
    for c0 in range(1, F.q):
        poly = [c0] + [0] * (n - 1) + [1]
        if is_irred_fq(F, poly):
            return poly
    # Try trinomial t^n + c1*t + c0
    for c1 in range(1, F.q):
        for c0 in range(1, F.q):
            poly = [c0, c1] + [0] * (n - 2) + [1]
            if is_irred_fq(F, poly):
                return poly
    raise RuntimeError(f"no irred poly of degree {n}")


class Fqn:
    """Extension K = F_q[t]/(mod) of degree n over F_q."""

    def __init__(self, F, mod):
        self.F = F
        self.mod = mod
        self.n = len(mod) - 1
        self.zero = (0,) * self.n
        self.one = (1,) + (0,) * (self.n - 1)
        # Precompute Frobenius matrix M[i][j] = coeff of t^j in (t^i)^q
        self.frob_mat = []
        for i in range(self.n):
            if i == 0:
                row = [1] + [0] * (self.n - 1)
            else:
                ti = [0] * i + [1]
                p = poly_powmod_fq(F, ti, F.q, mod)
                row = p + [0] * (self.n - len(p))
            self.frob_mat.append(row)

    def add(self, a, b):
        return tuple(self.F.add(x, y) for x, y in zip(a, b))

    def sub(self, a, b):
        return tuple(self.F.sub(x, y) for x, y in zip(a, b))

    def smul(self, c, a):
        return tuple(self.F.mul(c, x) for x in a)

    def mul(self, a, b):
        p = poly_mod_fq(self.F, poly_mul_fq(self.F, list(a), list(b)), self.mod)
        return tuple(p + [0] * (self.n - len(p)))

    def frob(self, a, k=1):
        cur = a
        for _ in range(k):
            out = [0] * self.n
            for i in range(self.n):
                ai = cur[i]
                if ai:
                    row = self.frob_mat[i]
                    for j in range(self.n):
                        if row[j]:
                            out[j] = self.F.add(out[j], self.F.mul(ai, row[j]))
            cur = tuple(out)
        return cur

    def is_base(self, a):
        return all(x == 0 for x in a[1:])

    def pow(self, a, e):
        res = self.one
        base = a
        while e > 0:
            if e & 1:
                res = self.mul(res, base)
            base = self.mul(base, base)
            e >>= 1
        return res


def rref_fq(F, rows):
    M = [list(r) for r in rows]
    piv = []
    rr = 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        pr = next((i for i in range(rr, len(M)) if M[i][c]), None)
        if pr is None:
            continue
        M[rr], M[pr] = M[pr], M[rr]
        iv = F.inv(M[rr][c])
        M[rr] = [F.mul(v, iv) for v in M[rr]]
        for i in range(len(M)):
            if i != rr and M[i][c]:
                f = M[i][c]
                M[i] = [F.sub(vi, F.mul(f, vr)) for vi, vr in zip(M[i], M[rr])]
        piv.append(c)
        rr += 1
    return M[:rr], piv


def kernel_fq(F, rows, ncol):
    R, piv = rref_fq(F, rows) if rows else ([], [])
    free = [c for c in range(ncol) if c not in piv]
    basis = []
    for fcol in free:
        v = [0] * ncol
        v[fcol] = 1
        for r, pc in zip(R, piv):
            v[pc] = F.neg(r[fcol])
        basis.append(v)
    return basis


def twisted_basis_fq(K, h):
    """F_q-basis (6 vectors in K^6) of U_h = {v : h F_k(v) = v}, v_{h(q)} = v_q^q."""
    n = K.n
    seen, basis = set(), []
    for q0 in range(6):
        if q0 in seen:
            continue
        cyc = [q0]
        while h[cyc[-1]] != q0:
            cyc.append(h[cyc[-1]])
        seen.update(cyc)
        k = len(cyc)
        assert n % k == 0
        # Generator of F_{q^k} inside K = F_{q^n}
        if k == 1:
            gam = K.one
        elif k == n:
            gam = (0, 1) + (0,) * (n - 2)  # t generates K over F_q!
        else:
            # Trace from K to F_{q^k} of powers of t
            gam = None
            for e in range(1, 20):
                z = K.pow((0, 1) + (0,) * (n - 2), e)
                gm = K.zero
                cur = z
                for _ in range(n // k):
                    gm = K.add(gm, cur)
                    cur = K.frob(cur, k)
                if K.frob(gm, k) == gm and all(K.frob(gm, j) != gm for j in range(1, k) if k % j == 0):
                    gam = gm
                    break
            assert gam is not None
        for i in range(k):
            gi = K.pow(gam, i)
            v = [K.zero] * 6
            cur = gi
            for qq in cyc:
                v[qq] = cur
                cur = K.frob(cur)
            basis.append(v)
    return basis


def lin_mul_K(K, pa, pb):
    out = {}
    for ea, ca in pa.items():
        for eb, cb in pb.items():
            e = tuple(x + y for x, y in zip(ea, eb))
            out[e] = K.add(out.get(e, K.zero), K.mul(ca, cb))
    return out


def twisted_cubic_fq(K, theta, h):
    F = K.F
    B = twisted_basis_fq(K, h)
    sums = []
    for v in B:
        sv = K.zero
        for q in range(6):
            sv = K.add(sv, v[q])
        assert K.is_base(sv)
        sums.append(sv[0])
    ker = kernel_fq(F, [sums], 6)
    assert len(ker) == 5
    Bp = []
    for kv in ker:
        vec = [K.zero] * 6
        for j in range(6):
            if kv[j]:
                vec = [K.add(vec[q], K.smul(kv[j], B[j][q])) for q in range(6)]
        # Verify h F_k(vec) == vec and sum(vec) == 0
        sv = K.zero
        for q in range(6):
            sv = K.add(sv, vec[q])
        assert sv == K.zero
        for q in range(6):
            assert K.frob(vec[q]) == vec[h[q]]
        Bp.append(vec)

    # Expand cubic in 5 variables over F_q
    lin = []
    for q in range(6):
        lin.append({tuple(1 if jj == j else 0 for jj in range(5)): Bp[j][q] for j in range(5)})
    poly = {}

    def acc(dct, scale):
        for e, cf in dct.items():
            poly[e] = K.add(poly.get(e, K.zero), K.smul(scale, cf))

    for q in range(6):
        acc(lin_mul_K(K, lin_mul_K(K, lin[q], lin[q]), lin[q]), F.one)
    for (i, j, k) in ORBIT_O:
        acc(lin_mul_K(K, lin_mul_K(K, lin[i], lin[j]), lin[k]), theta)

    coeffs = {}
    for e, cf in poly.items():
        assert K.is_base(cf), "twisted cubic not defined over F_q"
        if cf[0]:
            coeffs[e] = cf[0]

    # Build symmetric 5x5x5 tensor T[a][b][c]
    T = [[[0] * 5 for _ in range(5)] for _ in range(5)]
    for e, cf in coeffs.items():
        idx = [j for j in range(5) for _ in range(e[j])]
        perms = set(permutations(idx))
        share = F.div(cf, F.c(len(perms)))
        for a, b, c in perms:
            T[a][b][c] = F.add(T[a][b][c], share)
    return Bp, T


def marking_data(F, s):
    t = F.mul(s, s)
    s_m1 = F.sub(s, F.one)
    theta = F.div(F.c(6), s_m1)
    m = F.add(F.add(F.mul(theta, theta), F.smul(3, theta)), F.c(9))
    k = F.div(F.smul(18, F.add(t, F.c(3))), s_m1)

    # Phi(v) at v = 0, 1, 2, 3
    mi = F.inv(m)
    thi2 = F.inv(F.mul(theta, theta))
    vals = []
    for vi in range(4):
        v = F.c(vi)
        a = F.mul(F.sub(F.sub(F.neg(F.smul(3, v)), theta), F.c(3)), mi)
        b = F.mul(F.add(F.mul(F.add(theta, F.c(3)), v), theta), mi)
        a2 = F.mul(a, a)
        b2 = F.mul(b, b)
        a3 = F.mul(a2, a)
        b3 = F.mul(b2, b)
        Pab = F.sub(
            F.mul(theta, F.sub(F.sub(F.add(a3, F.mul(a2, b)), F.smul(2, F.mul(a, b2))), b3)),
            F.smul(3, F.mul(F.mul(a, b), F.add(a, b))),
        )
        term = F.mul(F.mul(F.sub(F.smul(3, a), F.mul(theta, b)), v), thi2)
        vals.append(F.neg(F.add(Pab, term)))

    # Vandermonde solve for (delta, gamma, beta, alpha)
    rows = [[F.pow(F.c(vi), e) for e in range(4)] + [vals[vi]] for vi in range(4)]
    R, _ = rref_fq(F, rows)
    delta, gamma, beta, alpha = (R[i][4] for i in range(4))

    d = F.sub(t, F.c(5))
    d2 = F.mul(d, d)
    d3 = F.mul(d2, d)
    A = F.mul(F.mul(F.c(-27), d2), F.mul(F.add(t, F.c(3)), F.add(t, F.c(27))))
    B = F.mul(
        F.mul(F.c(54), d3),
        F.mul(F.add(t, F.c(27)), F.sub(F.add(F.mul(t, t), F.smul(18, t)), F.c(27))),
    )
    return {
        "s": s, "t": t, "theta": theta, "m": m, "k": k,
        "alpha": alpha, "beta": beta, "gamma": gamma, "delta": delta,
        "A": A, "B": B,
    }


def write_config(out_path, F, K, mk, Bp, T, h_name, h_perm):
    prim = F.find_primitive()
    lines = []
    lines.append(f"{F.p} {F.d0} {F.nonres} {prim}")
    lines.append(f"{K.n}")
    lines.append(" ".join(str(c) for c in K.mod))
    for row in K.frob_mat:
        lines.append(" ".join(str(c) for c in row))
    lines.append(
        f"{mk['s']} {mk['theta']} {mk['k']} {mk['alpha']} {mk['beta']} "
        f"{mk['gamma']} {mk['delta']} {mk['A']} {mk['B']}"
    )
    # Bp: 5 x 6 x n
    for j in range(5):
        for q in range(6):
            lines.append(" ".join(str(c) for c in Bp[j][q]))
    # T: 125 ints
    flat_T = [T[a][b][c] for a in range(5) for b in range(5) for c in range(5)]
    lines.append(" ".join(str(c) for c in flat_T))
    # EDGE_G: for each (i, j) with i != j, the two g^{-1} in A5 with g(4)=i, g(5)=j
    edge_g = {}
    for g in A5:
        edge_g.setdefault((g[4], g[5]), []).append(inverse(g))
    for i in range(6):
        for j in range(6):
            if i == j:
                continue
            g0, g1 = edge_g[(i, j)]
            lines.append(f"{i} {j} " + " ".join(map(str, g0)) + " " + " ".join(map(str, g1)))
    Path(out_path).write_text("\n".join(lines) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--p", type=int, required=True)
    ap.add_argument("--d0", type=int, required=True)
    ap.add_argument("--nonres", type=int, default=0)
    ap.add_argument("--s0", type=int, required=True)
    ap.add_argument("--s1", type=int, default=0)
    ap.add_argument("--rep", choices=list(REPS.keys()), required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    F = Fq(args.p, args.d0, args.nonres)
    s = F.c(args.s0) if args.d0 == 1 else F.from_pair(args.s0, args.s1)
    mk = marking_data(F, s)
    h = REPS[args.rep]
    n = order(h)
    mod = find_irred_poly(F, n)
    K = Fqn(F, mod)
    Bp, T = twisted_cubic_fq(K, mk["theta"], h)
    write_config(args.out, F, K, mk, Bp, T, args.rep, h)
    print(f"Wrote {args.out}: p={args.p}^{args.d0}, s=({args.s0},{args.s1}), rep={args.rep}, n={n}, mod={mod}")


if __name__ == "__main__":
    main()
