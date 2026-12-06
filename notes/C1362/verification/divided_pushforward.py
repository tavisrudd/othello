#!/usr/bin/env python3
"""C1362: two-adic divided pushforward through the six-axis kernel K_2.

Finite checks only (no geometry is computed here):
  1. The A5 = PSL2(F5) commutant on H_2 (sum-even labels mod 2, modulo 1) is F_4.
  2. The five candidate halves of H_2 (x) R[2]: two exotic (ker mu, ker mu-bar for the
     F_4 structures) and three rational (H_2 (x) C). Each is 4-dimensional and A5-stable;
     the exotic ones are stable under the order-three Galois element C on R[2].
  3. For M = preimage of a half in L = Lambda (x) T (rank 10), [L:M] = 2^6.
  4. Phi(wedge^5 M), Phi = det of the 5x5 matrix of linear forms (label determinant times
     elliptic product), has content exactly 2 for the exotic halves, and Phi/2 mod 2 spans
     N_1 = Q.R[2], Q = X^4+X^2Y^2+Y^4.  Controls: Phi(wedge^5 L) has content 1; rational halves.
  5. Sym^5 R[2] = N_1 (+) T'/2T, T'/2T = <X^5, X^4Y, XY^4, Y^5>; both GL2(F_2)-stable;
     N_1 has no C-invariants; the C-invariants of Sym^5 lie in T'/2T.
Usage: divided_pushforward.py NATIVE_DRIVER|--portable  (writes certificate.json beside it)
"""
import itertools, json, math, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

# ---------- F_2 linear algebra: native Ergodis driver, portable fallback, cross-checked ----
def rb_portable(rows, ncols):
    rows = [list(r) for r in rows]
    basis, piv = [], []
    for r in rows:
        r = [v % 2 for v in r]
        for b, p in zip(basis, piv):
            if r[p]:
                r = [(a + c) % 2 for a, c in zip(r, b)]
        if any(r):
            p = r.index(1)
            for i, b in enumerate(basis):
                if b[p]:
                    basis[i] = [(a + c) % 2 for a, c in zip(b, r)]
            basis.append(r); piv.append(p)
    order = sorted(range(len(basis)), key=lambda i: piv[i])
    return [basis[i] for i in order]

def ns_portable(rows, ncols):
    red = rb_portable(rows, ncols)
    piv = [r.index(1) for r in red]
    free = [c for c in range(ncols) if c not in piv]
    out = []
    for f in free:
        v = [0] * ncols; v[f] = 1
        for r, p in zip(red, piv):
            if r[f]:
                v[p] = 1
        out.append(v)
    return out

class F2:
    def __init__(self, driver):
        self.driver = driver
        self.calls = 0
    def _native(self, mode, rows, ncols):
        line = f"{mode} {len(rows)} {ncols} " + " ".join(str(v % 2) for r in rows for v in r)
        out = subprocess.run([self.driver], input=line + "\n", capture_output=True,
                             text=True, check=True, timeout=60).stdout.split()
        k = int(out[0]); vals = list(map(int, out[1:]))
        return [vals[i * ncols:(i + 1) * ncols] for i in range(k)]
    def rb(self, rows, ncols):
        self.calls += 1
        port = rb_portable(rows, ncols) if rows else []
        if self.driver and rows:
            nat = self._native("rb", rows, ncols)
            assert sorted(map(tuple, nat)) == sorted(map(tuple, port)), "native/portable rb mismatch"
        return port
    def ns(self, rows, ncols):
        self.calls += 1
        port = ns_portable(rows, ncols)
        if self.driver and rows:
            nat = self._native("ns", rows, ncols)
            assert len(nat) == len(port), "native/portable null-space dimension mismatch"
            assert len(rb_portable(nat + port, ncols)) == len(port), "null spaces differ"
        return port
    def rank(self, rows, ncols):
        return len(self.rb(rows, ncols)) if rows else 0

def matmul(A, B, mod=None):
    C = [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
    return [[v % mod for v in r] for r in C] if mod else C

# ---------- A5 on Lambda = Z^6/Z1, basis e1..e5 (points 0..4); e0 = infinity ------------
PTS = ['inf', 0, 1, 2, 3, 4]
def mob(a, b, c, d):
    def f(z):
        if z == 'inf':
            return 'inf' if c % 5 == 0 else (a * pow(c, -1, 5)) % 5
        den = (c * z + d) % 5
        return 'inf' if den == 0 else ((a * z + b) * pow(den, -1, 5)) % 5
    return [PTS.index(f(p)) for p in PTS]
GENS = [mob(1, 1, 0, 1), mob(0, 4, 1, 0)]  # z+1, -1/z generate PSL2(F5)

def lam_matrix(perm):
    """Matrix (columns = images of e1..e5) on Lambda = Z^6/Z1 in basis e1..e5."""
    cols = []
    for i in range(1, 6):
        j = perm[i]
        v = [0] * 5
        if j == 0:
            v = [-1] * 5
        else:
            v[j - 1] = 1
        cols.append(v)
    return [[cols[c][r] for c in range(5)] for r in range(5)]

def group_closure(gens):
    seen = {tuple(range(6))}; frontier = [tuple(range(6))]
    while frontier:
        new = []
        for p in frontier:
            for g in gens:
                q = tuple(g[p[i]] for i in range(6))
                if q not in seen:
                    seen.add(q); new.append(q)
        frontier = new
    return seen

def main():
    driver = None if sys.argv[1] == "--portable" else sys.argv[1]
    F = F2(driver)
    cert = {}
    assert len(group_closure(GENS)) == 60
    cert["A5_order"] = 60
    LG = [lam_matrix(g) for g in GENS]
    # H_2 basis in Lambda/2 coordinates (sum-even): h1=e1+e2, h2=e2+e3, h3=e3+e4, h4=e4+e5
    Hb = [[1, 1, 0, 0, 0], [0, 1, 1, 0, 0], [0, 0, 1, 1, 0], [0, 0, 0, 1, 1]]
    def to_H(v):  # coordinates of an even-sum mod-2 vector in the H basis
        v = [x % 2 for x in v]; c = [0] * 4
        assert sum(v) % 2 == 0
        for i in range(4):
            c[i] = v[i]; v[i] = 0; v[i + 1] ^= c[i]
        assert not any(v)
        return c
    def act_H(M):
        cols = []
        for h in Hb:
            img = [sum(M[r][k] * h[k] for k in range(5)) for r in range(5)]
            cols.append(to_H(img))
        return [[cols[c][r] for c in range(4)] for r in range(4)]
    HG = [act_H(M) for M in LG]
    # 1. commutant: X (4x4) with X g = g X for both generators; unknowns X[r][c] at 4r+c
    eqs = []
    for g in HG:
        for i in range(4):
            for j in range(4):
                row = [0] * 16
                for k in range(4):
                    row[4 * i + k] ^= g[k][j]      # (X g)_{ij} = sum_k X_ik g_kj
                    row[4 * k + j] ^= g[i][k]      # (g X)_{ij} = sum_k g_ik X_kj
                eqs.append(row)
    comm = F.ns(eqs, 16)
    cert["commutant_dim_F2"] = len(comm)
    assert len(comm) == 2
    I4 = [[int(i == j) for j in range(4)] for i in range(4)]
    cand = [[[ (a * comm[0][4*i+j] + b * comm[1][4*i+j]) % 2 for j in range(4)] for i in range(4)]
            for a in (0, 1) for b in (0, 1)]
    J = next(X for X in cand if X != I4 and any(any(r) for r in X)
             and [[(matmul(X, X, 2)[i][j] + X[i][j] + I4[i][j]) % 2 for j in range(4)] for i in range(4)] == [[0]*4]*4)
    J2 = matmul(J, J, 2)
    cert["J_on_H2"] = J
    # R[2] with basis X, Y; Galois order-three element C: X -> Y, Y -> X+Y (columns)
    C = [[0, 1], [1, 1]]
    # 2. halves in H_2 (x) R[2]; vector index 2*h + r
    def vec(hcoords, r):
        v = [0] * 8
        for i, c in enumerate(hcoords):
            if c: v[2 * i + r] ^= 1
        return v
    def colsof(M, j): return [M[i][j] for i in range(len(M))]
    halves = {}
    for name, Jx in (("exotic_mu", J), ("exotic_mubar", J2)):
        rows = []
        for j in range(4):
            h = [int(i == j) for i in range(4)]
            a = vec(h, 1); b = vec(colsof(Jx, j), 0)   # h(x)Y + J(h)(x)X
            rows.append([(p + q) % 2 for p, q in zip(a, b)])
        halves[name] = rows
    for name, c in (("rational_X", (1, 0)), ("rational_Y", (0, 1)), ("rational_XY", (1, 1))):
        rows = []
        for j in range(4):
            h = [int(i == j) for i in range(4)]
            v = [0] * 8
            for r in range(2):
                if c[r]:
                    v = [(p + q) % 2 for p, q in zip(v, vec(h, r))]
            rows.append(v)
        halves[name] = rows
    def apply(gH, gR, v):
        out = [0] * 8
        for i in range(4):
            for r in range(2):
                if v[2 * i + r]:
                    for i2 in range(4):
                        for r2 in range(2):
                            if gH[i2][i] and gR[r2][r]:
                                out[2 * i2 + r2] ^= 1
        return out
    I2 = [[1, 0], [0, 1]]
    stab = {}
    for name, rows in halves.items():
        assert F.rank(rows, 8) == 4
        a5 = all(F.rank(rows + [apply(g, I2, v) for v in rows], 8) == 4 for g in HG)
        gal = F.rank(rows + [apply(I4, C, v) for v in rows], 8) == 4
        stab[name] = {"A5_stable": a5, "C_stable": gal}
        assert a5
    assert len({tuple(sorted(map(tuple, F.rb(r, 8)))) for r in halves.values()}) == 5
    cert["halves"] = stab
    # 3-4. lattice M and Phi
    def lift_M(rows):
        # L = Z^{5x2}, index 2*label + r with labels e1..e5. Lift H-coords to Lambda coords.
        gens = []
        for v in rows:
            w = [0] * 10
            for i in range(4):
                for r in range(2):
                    if v[2 * i + r]:
                        for k in range(5):
                            if Hb[i][k]:
                                w[2 * k + r] += 1
            gens.append(w)
        gens += [[2 * int(i == j) for j in range(10)] for i in range(10)]
        return hnf(gens)
    def hnf(gens):
        A = [list(r) for r in gens]; basis = []
        for col in range(10):
            rowsc = [r for r in A if r[col] != 0]
            rest = [r for r in A if r[col] == 0]
            while len(rowsc) > 1:
                rowsc.sort(key=lambda r: abs(r[col]))
                p = rowsc[0]
                new = [p]
                for r in rowsc[1:]:
                    q = r[col] // p[col]
                    r2 = [a - q * b for a, b in zip(r, p)]
                    (new if r2[col] else rest).append(r2)
                rowsc = new
            if rowsc:
                basis.append(rowsc[0])
            A = rest
        assert len(basis) == 10
        return basis
    def det_int(B):
        n = len(B); M = [[__import__('fractions').Fraction(x) for x in r] for r in B]; d = 1
        for c in range(n):
            p = next(r for r in range(c, n) if M[r][c] != 0)
            if p != c: M[c], M[p] = M[p], M[c]; d = -d
            d *= M[c][c]
            for r in range(c + 1, n):
                f = M[r][c] / M[c][c]
                M[r] = [a - f * b for a, b in zip(M[r], M[c])]
        return int(d)
    def polymul(p, q):
        out = [0] * (len(p) + len(q) - 1)
        for i, a in enumerate(p):
            if a:
                for j, b in enumerate(q):
                    out[i + j] += a * b
        return out
    PERMS = list(itertools.permutations(range(5)))
    def sign(p):
        s = 1
        for i in range(5):
            for j in range(i + 1, 5):
                if p[i] > p[j]: s = -s
        return s
    SG = [sign(p) for p in PERMS]
    def phi(vs):  # coefficients of X^{5-i} Y^i, i = 0..5
        tot = [0] * 6
        for p, s in zip(PERMS, SG):
            poly = [1]
            for k in range(5):
                v = vs[k]; lab = p[k]
                poly = polymul(poly, [v[2 * lab], v[2 * lab + 1]])  # a X + b Y as [a, b]
                if not any(poly): break
            if any(poly):
                tot = [t + s * c for t, c in zip(tot, poly)]
        return tot
    def image(basis):
        vals = [phi([basis[i] for i in S]) for S in itertools.combinations(range(10), 5)]
        g = 0
        for v in vals:
            for c in v: g = math.gcd(g, c)
        span = F.rb([[c // g % 2 for c in v] for v in vals], 6)
        return g, span
    QX = [1, 0, 1, 0, 1, 0]; QY = [0, 1, 0, 1, 0, 1]
    E = [[int(i == j) for j in range(10)] for i in range(10)]
    gL, spanL = image(E)
    cert["control_L"] = {"content": gL, "span_rank": len(spanL)}
    assert gL == 1 and len(spanL) == 6
    res = {}
    for name, rows in halves.items():
        Mb = lift_M(rows)
        idx = abs(det_int(Mb))
        g, span = image(Mb)
        entry = {"index_L_over_M": idx, "content": g, "span_rank": len(span), "span": span}
        if name.startswith("exotic"):
            assert idx == 2 ** 6 and g == 2 and len(span) == 2
            assert F.rank(span + [QX, QY], 6) == 2
            entry["span_equals_N1"] = True
        res[name] = entry
    cert["halves_image"] = res
    # 5. N_1 versus T'/2T
    TP = [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]]
    assert [math.comb(5, i) % 2 for i in range(6)] == [1, 1, 0, 0, 1, 1]
    cert["N1_plus_Tprime_rank"] = F.rank([QX, QY] + TP, 6)
    assert cert["N1_plus_Tprime_rank"] == 6
    def sym5(g):  # action on coefficient vectors of X^{5-i}Y^i for g acting on (X, Y) columns
        x = g[0][0], g[1][0]; y = g[0][1], g[1][1]   # images of X and Y as a X + b Y
        cols = []
        for i in range(6):
            poly = [1]
            for _ in range(5 - i): poly = polymul(poly, [x[0], x[1]])
            for _ in range(i): poly = polymul(poly, [y[0], y[1]])
            cols.append([c % 2 for c in poly])
        return [[cols[c][r] for c in range(6)] for r in range(6)]
    GL2 = [[[a, b], [c, d]] for a in (0, 1) for b in (0, 1) for c in (0, 1) for d in (0, 1) if (a * d + b * c) % 2]
    def stable(sub, g):
        S = sym5(g); imgs = [[sum(S[r][k] * v[k] for k in range(6)) % 2 for r in range(6)] for v in sub]
        return F.rank(sub + imgs, 6) == F.rank(sub, 6)
    cert["N1_GL2_stable"] = all(stable([QX, QY], g) for g in GL2)
    cert["Tprime_GL2_stable"] = all(stable(TP, g) for g in GL2)
    assert cert["N1_GL2_stable"] and cert["Tprime_GL2_stable"]
    SC = sym5(C)
    fix = F.ns([[(SC[r][k] + (r == k)) % 2 for k in range(6)] for r in range(6)], 6)
    cert["C_invariants_dim"] = len(fix)
    cert["C_invariants_in_Tprime"] = F.rank(TP + fix, 6) == 4
    cert["N1_C_invariants_dim"] = sum(1 for a in (0, 1) for b in (0, 1) if (a or b) and
        [(a * x + b * y) % 2 for x, y in zip(QX, QY)] in [[sum(SC[r][k] * v[k] for k in range(6)) % 2 for r in range(6)] for v in [[(a * x + b * y) % 2 for x, y in zip(QX, QY)]]])
    assert len(fix) == 2 and cert["C_invariants_in_Tprime"] and cert["N1_C_invariants_dim"] == 0
    cert["f2_backend"] = "ergodis-native+portable" if driver else "portable"
    cert["f2_calls"] = F.calls
    Path(__import__("os").environ.get("CERT_OUT", HERE / "certificate.json")).write_text(json.dumps(cert, indent=1, sort_keys=True) + "\n")
    print("OK", json.dumps({k: cert[k] for k in ("commutant_dim_F2", "N1_plus_Tprime_rank", "C_invariants_dim", "f2_backend")}))
    for name, e in res.items():
        print(name, "index", e["index_L_over_M"], "content", e["content"], "span_rank", e["span_rank"])

if __name__ == "__main__":
    main()
