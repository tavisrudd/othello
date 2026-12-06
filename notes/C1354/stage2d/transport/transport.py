"""C1354 Stage 2d task 3: archimedean Green transport of the BST normal function.

Certified (python-flint ball arithmetic) evaluation of the family-frame Green
potential of the BST normal function on the double cover s^2 = a - 2 of BST's
a-line, anchored at the double-conic point s = 0 (a = 2, t = infinity), where
the Ceresa difference Xi vanishes (Stage 2a).

Conventions (Stage 2a/2b, heights-note green-continuation section with m = 3):
  * Good frame on the s-line: X = s^2 X', Y = s^3 Y', omega' = s omega,
    eta' = X' omega' = eta / s.  Y_good = diag(s, 1/s) Y_BST.  Then
        dY_good/ds = (s / (2 (s^2+3))) [[-1, 1/(s^2+4)], [-(s^2+4), 1]] Y_good,
    regular at s = 0 (derived in transport.py docstring of stage2d; checked
    numerically below against the a-line system of Stage 2a).
  * Source of Xi in flat Betti coordinates (values on the product cycles with
    k B-factors), with C = 1/(4 pi^2) = -(2 pi i)^-2 (Stage 2b, exact):
        dv/ds = 2 C (4 s^4 + 45 s^2 + 108) / s^4 * w_good,
        w_good = (P^3, P^2 Q, P Q^2, Q^3), (P, Q) = first row of Y_good.
  * Cup Q(x, y) = sum_k (-1)^k binom(3,k) x_k y_{3-k}.
  * Regular gauge at s = 0: h = s^-3 (alpha . F) + s^-1 (beta . F), F = (f0, f1)
    the moving F^2 basis (omega'^3, omega'^2 eta'); v_r = v + h is holomorphic
    and odd, v_r(0) = 0.
  * Potential P = -2 pi Im( Q(v_r, sigma) + int_0^s Q(v_r, dv_r) ), sigma real
    with v_r - sigma in F^2.  P(0) = 0 (anchor: Xi_0 = 0).
The potential is computed for Xi (C = 1/(4 pi^2)); BST's A = P_* Xi has 9x it
and Pi Ce(V) has 1/4 of it (Stage 2c: P_* Xi = 3 Pi Xi = 6 Pi Ce).

Replay: uv run -q --with python-flint==0.9.0 python transport.py
"""
import sys
from math import comb

from flint import acb, acb_series, arb, arb_mat, acb_mat, ctx

ctx.prec = 800
N = 240                      # Taylor order per step
DIV = 5.0                    # step <= distance to the nearest singular point / DIV
ctx.cap = N + 10
I = acb(0, 1)
PI = arb.pi()
C = 1 / (4 * PI ** 2)        # source scale of Xi
ROOTS = [I * arb(3).sqrt(), -I * arb(3).sqrt(), 2 * I, -2 * I]   # s^2 = -3, -4


def mag(z):
    return abs(z).abs_upper()


def err(e):
    e = arb(0, arb(e).abs_upper())
    return acb(e, e)


def ser(lst):
    return acb_series(lst, prec=N)


def evalser(s, t):
    """Evaluate a truncated series at tau = t."""
    tot = acb(0)
    for x in reversed(s.coeffs()):
        tot = tot * t + x
    return tot


def integ01(s):
    return sum((x / (k + 1) for k, x in enumerate(s.coeffs())), acb(0))


def Qform(x, y):
    return sum(((-1) ** k * comb(3, k) * x[k] * y[3 - k] for k in range(4)), x[0] * 0)


def sym_coords(r1, r2, r3):
    """Coordinates x_k (k = 0..3) of the symmetric tensor r1 r2 r3, each r = (value on A, value on B)."""
    out = []
    # coefficient of X^{3-k} Y^k in (r1A X + r1B Y)(r2A X + r2B Y)(r3A X + r3B Y), divided by binom(3,k)
    for k in range(4):
        tot = 0
        for bits in range(8):
            ks = [(bits >> i) & 1 for i in range(3)]
            if sum(ks) != k:
                continue
            term = 1
            for r, b in zip((r1, r2, r3), ks):
                term = term * r[b]
            tot = tot + term
        out.append(tot / comb(3, k))
    return out


# ---------------------------------------------------------------- period series
def Yseries(c, H, Y0):
    """Taylor coefficients in tau (s = c + H tau) of Y_good, as 2x2 lists of coefficient lists."""
    s = [c, H]
    def pm(p, q):
        r = [acb(0)] * (len(p) + len(q) - 1)
        for i, x in enumerate(p):
            for j, y in enumerate(q):
                r[i + j] += x * y
        return r
    s2p3 = pm(s, s); s2p3[0] += 3
    s2p4 = pm(s, s); s2p4[0] += 4
    D = [2 * x for x in pm(s2p3, s2p4)]
    sq4 = s2p4
    Nm = [[[-x for x in pm(s, sq4)], list(s)],
          [[-x for x in pm(s, pm(sq4, sq4))], pm(s, sq4)]]
    Nm = [[[H * x for x in e] for e in row] for row in Nm]
    ser_ = [[[Y0[r][j]] for j in range(2)] for r in range(2)]
    for n in range(N - 1):
        for j in range(2):
            new = []
            for r in range(2):
                tot = acb(0)
                for k2 in range(2):
                    poly = Nm[r][k2]
                    for k in range(min(n, len(poly) - 1) + 1):
                        tot += poly[k] * ser_[k2][j][n - k]
                for k in range(1, min(n + 1, len(D) - 1) + 1):
                    tot -= D[k] * (n - k + 1) * ser_[r][j][n - k + 1]
                new.append(tot / ((n + 1) * D[0]))
            for r in range(2):
                ser_[r][j].append(new[r])
    return ser_


def A_bound(m3, m4, smax):
    """Row-sum bound of A(s) given |s^2+3| >= m3, |s^2+4| >= m4, |s| <= smax (entrywise)."""
    a11 = smax / (2 * m3)
    a12 = smax / (2 * m3 * m4)
    a21 = smax * (smax ** 2 + 4) / (2 * m3)
    return max(a11 + a12, a21 + a11)


def disc_bounds(c, H, R=2):
    """Bounds on the closed disc |tau| <= R: |A| (row-sum, d/ds), smin, smax."""
    rad = mag(H) * R
    gaps = [abs(c - z).abs_lower() - rad for z in ROOTS]
    assert all(g > 0 for g in gaps), (c, H)
    smax = mag(c) + rad
    B = A_bound(gaps[0] * gaps[1], gaps[2] * gaps[3], smax)
    smin = abs(c).abs_lower() - rad
    return B, smin, smax


# ---------------------------------------------------------------- one step (c != 0)
class Gauge:
    def __init__(self, alpha, beta):
        self.alpha, self.beta = alpha, beta


def F_of(Yr):
    """(f0, f1) coordinate vectors from period rows (scalars or series)."""
    w = (Yr[0][0], Yr[0][1])
    e = (Yr[1][0], Yr[1][1])
    return sym_coords(w, w, w), sym_coords(w, w, e)


def step(c, H, Y0, v0, gauge, want_series=False):
    B, smin, smax = disc_bounds(c, H)
    assert smin > 0
    Ys = Yseries(c, H, Y0)
    Yser = [[ser(Ys[r][j]) for j in range(2)] for r in range(2)]
    sS = ser([c, H])
    f0, f1 = F_of(Yser)
    wv = f0
    src = 2 * C * (4 * sS ** 4 + 45 * sS ** 2 + 108) / sS ** 4 * H
    dv = [src * x for x in wv]
    v = [ser([v0[k]]) + dv[k].integral() for k in range(4)]
    inv = 1 / sS
    phi = [gauge.alpha[i] * inv ** 3 + gauge.beta[i] * inv for i in range(2)]
    h = [phi[0] * f0[k] + phi[1] * f1[k] for k in range(4)]
    vr = [v[k] + h[k] for k in range(4)]
    dvr = [x.derivative() for x in vr]
    J = Qform(vr, dvr)
    # ---- rigorous majorants on |tau| <= 2
    V = max(mag(Y0[r][0]) + mag(Y0[r][1]) for r in range(2)) * (2 * mag(H) * B).exp()
    V3 = V ** 3
    S = 2 * mag(C) * (4 * smax ** 4 + 45 * smax ** 2 + 108) / smin ** 4
    Mdv = mag(H) * S * V3
    Mv = max(mag(x) for x in v0) + 2 * Mdv
    a_, b_ = [mag(x) for x in gauge.alpha], [mag(x) for x in gauge.beta]
    Mphi = sum(a_[i] / smin ** 3 + b_[i] / smin for i in range(2))
    Mdphi = sum(3 * a_[i] / smin ** 4 + b_[i] / smin ** 2 for i in range(2))
    Mh = Mphi * V3
    Mdh = Mdphi * V3 + Mphi * 3 * V3 * B
    Mr = Mv + Mh
    Mdr = mag(H) * (S * V3 + Mdh)
    MJ = 8 * Mr * Mdr
    tail = 2 * arb(2) ** (1 - N)
    tailJ = 2 * arb(2) ** (3 - N)
    Y1 = [[evalser(Yser[r][j], acb(1)) + err(V * tail) for j in range(2)] for r in range(2)]
    v1 = [evalser(v[k], acb(1)) + err(Mv * tail) for k in range(4)]
    Jint = integ01(ser(J.coeffs()[:N - 2])) + err(MJ * tailJ)
    return Y1, v1, Jint


def h_at(s, Y, gauge):
    f0, f1 = F_of(Y)
    phi = [gauge.alpha[i] / s ** 3 + gauge.beta[i] / s for i in range(2)]
    return [phi[0] * f0[k] + phi[1] * f1[k] for k in range(4)]


# ---------------------------------------------------------------- first segment at s = 0
def first_segment(Y0, s1, rho0):
    """Laurent expansion at s = 0 (H = 1), regular gauge, values at s1 (|s1| < rho0 < sqrt 3)."""
    Ys = Yseries(acb(0), acb(1), Y0)
    Yser = [[ser(Ys[r][j]) for j in range(2)] for r in range(2)]
    f0, f1 = F_of(Yser)
    sS = ser([0, 1])
    num = [2 * C * (4 * sS ** 4 + 45 * sS ** 2 + 108) * x for x in f0]   # dv/ds = num / s^4
    nc = [x.coeffs() + [acb(0)] * (N - len(x.coeffs())) for x in num]
    for k in range(4):
        for n in (1, 3):
            assert nc[k][n] == 0, "odd Laurent coefficient not exactly zero"
    vm3 = [-nc[k][0] / 3 for k in range(4)]       # coefficient of s^-3 in v
    vm1 = [-nc[k][2] for k in range(4)]           # coefficient of s^-1 in v
    F0c = [x.coeffs() + [acb(0)] * (N - len(x.coeffs())) for x in f0]
    F1c = [x.coeffs() + [acb(0)] * (N - len(x.coeffs())) for x in f1]
    # alpha . F(0) = -vm3 ; alpha . F_2 + beta . F(0) = -vm1  (4 equations, 2 unknowns each)
    def solve2(rhs, cols):
        best = None
        for (i, j) in [(0, 1), (0, 3), (1, 2), (0, 2), (1, 3), (2, 3)]:
            M = acb_mat([[cols[0][i], cols[1][i]], [cols[0][j], cols[1][j]]])
            d = M.det()
            if not d.contains(0):
                x = M.solve(acb_mat([[rhs[i]], [rhs[j]]]))
                best = [x[0, 0], x[1, 0]]
                break
        assert best is not None
        res = [cols[0][k] * best[0] + cols[1][k] * best[1] - rhs[k] for k in range(4)]
        assert all(r.contains(0) for r in res), res
        return best, max(mag(r) for r in res)
    alpha, r1 = solve2([-x for x in vm3], [[F0c[k][0] for k in range(4)], [F1c[k][0] for k in range(4)]])
    rhs2 = [-vm1[k] - alpha[0] * F0c[k][2] - alpha[1] * F1c[k][2] for k in range(4)]
    beta, r2 = solve2(rhs2, [[F0c[k][0] for k in range(4)], [F1c[k][0] for k in range(4)]])
    gauge = Gauge(alpha, beta)
    # regular coefficients of v_r: s^m (m >= 0): num_{m+3}/m (m >= 1) + alpha.F_{m+3} + beta.F_{m+1}
    vr = []
    for k in range(4):
        co = [acb(0)] * (N - 4)
        for m in range(0, N - 4):
            x = alpha[0] * F0c[k][m + 3] + alpha[1] * F1c[k][m + 3] + beta[0] * F0c[k][m + 1] + beta[1] * F1c[k][m + 1]
            if m >= 1:
                x += nc[k][m + 3] / m
            co[m] = x
        vr.append(ser(co))
    dvr = [x.derivative() for x in vr]
    J = Qform(vr, dvr)
    # ---- majorants (Cauchy on |s| = rho0)
    smax = arb(rho0)
    assert smax ** 2 < 3
    Bv = A_bound(3 - smax ** 2, 4 - smax ** 2, smax)
    V = max(mag(Y0[r][0]) + mag(Y0[r][1]) for r in range(2)) * (smax * Bv).exp()
    V3 = V ** 3
    Mnum = 2 * mag(C) * (4 * smax ** 4 + 45 * smax ** 2 + 108) * V3
    a_, b_ = [mag(x) for x in alpha], [mag(x) for x in beta]
    K = (Mnum + (a_[0] + a_[1]) * V3) / smax ** 3 + (b_[0] + b_[1]) * V3 / smax   # |coef s^m| <= K rho0^-m
    r = mag(s1) / smax
    assert r < 1
    # tails at s1: v_r, v_r' (coef (m) K rho^-m), and J = Q(v_r, v_r') integrated
    geo = r ** (N - 4) / (1 - r)
    vtail = K * geo
    # J coefficients: |J_m| <= 8 * sum_{i+j=m} K rho^-i (j+1) K rho^-(j+1) <= 8 K^2 rho^-(m+1) (m+1)^2
    Mstart = N - 6
    Jtail = 8 * K ** 2 * mag(s1) / smax * (Mstart + 1) * r ** Mstart / (1 - r) ** 2
    Ytail = V * (mag(s1) / smax) ** N / (1 - r)
    ev = lambda S_: evalser(S_, s1)
    Y1 = [[ev(Yser[rr][j]) + err(Ytail) for j in range(2)] for rr in range(2)]
    vr1 = [ev(x) + err(vtail) for x in vr]
    Jc = J.coeffs()[:N - 6]
    Jint = sum((x * s1 ** (m + 1) / (m + 1) for m, x in enumerate(Jc)), acb(0)) + err(Jtail)
    h1 = h_at(s1, Y1, gauge)
    v1 = [vr1[k] - h1[k] for k in range(4)]
    return gauge, Y1, v1, vr1, Jint, (r1, r2)


# ---------------------------------------------------------------- endpoint
def sigma_and_L(Y, vr):
    w = (Y[0][0], Y[0][1])
    wb = (w[0].conjugate(), w[1].conjugate())
    cols = [sym_coords(w, w, w), sym_coords(w, w, wb), sym_coords(w, wb, wb), sym_coords(wb, wb, wb)]
    M = acb_mat([[cols[j][k] for j in range(4)] for k in range(4)])
    diff = acb_mat([[vr[k] - vr[k].conjugate()] for k in range(4)])
    y = M.solve(diff)
    f = [y[0, 0] * cols[0][k] + y[1, 0] * cols[1][k] for k in range(4)]
    sigma = [vr[k] - f[k] for k in range(4)]
    imag_sigma = max(mag(x.imag) for x in sigma)
    return sigma, imag_sigma


def potential(Y, vr, Jtot):
    sigma, ims = sigma_and_L(Y, vr)
    L = Qform(vr, sigma)
    return -2 * PI * (L + Jtot).imag, ims


def run_path(start, verts, maxh):
    """start = (s, Y, v, Jtot, gauge); polygon verts; steps with 2|H| < dist/1.25 to singular points and 0."""
    s, Y, v, Jt, gauge = start
    steps = 0
    for e in verts:
        while True:
            dist = min([abs(s - z).abs_lower() for z in ROOTS] + [abs(s).abs_lower()])
            hmax = min(float(dist) / DIV, maxh)
            seg = e - s
            L_ = float(mag(seg))
            if L_ <= hmax:
                H = seg
                last = True
            else:
                H = seg * (arb(hmax) / mag(seg))
                H = acb(H.real.mid(), H.imag.mid())
                last = False
            Y, v, J = step(s, H, Y, v, gauge)
            Jt += J
            steps += 1
            if last:
                s = e
                break
            s = s + H
    return s, Y, v, Jt, steps


def endpoint_value(s, Y, v, Jt, gauge):
    h = h_at(s, Y, gauge)
    vr = [v[k] + h[k] for k in range(4)]
    return potential(Y, vr, Jt)


# ---------------------------------------------------------------- initial periods via the a-line
def initial_Y0():
    sys.path.insert(0, "../../stage2a")
    import kernel_certificate as kc
    kc.ORDER = 200
    Ya = kc.initial_periods()
    verts = [acb(-3) / 2, acb(-3) / 2 + acb(3) / 2 * I, acb(9) / 4 + acb(3) / 2 * I, acb(9) / 4]
    Y1, _, steps = kc.integrate(verts, Ya, [])
    s1 = acb(1) / 2
    Yg = [[s1 * Y1[0][0], s1 * Y1[0][1]], [Y1[1][0] / s1, Y1[1][1] / s1]]
    # transport in s from 1/2 to 0 with the s-system (no source needed)
    s = s1
    g0 = Gauge([acb(0), acb(0)], [acb(0), acb(0)])
    Y = Yg
    for _ in range(5):
        H = acb(-1) / 10
        Ys = Yseries(s, H, Y)
        B, _, _ = disc_bounds(s, H)
        V = max(mag(Y[r][0]) + mag(Y[r][1]) for r in range(2)) * (2 * mag(H) * B).exp()
        Y = [[evalser(ser(Ys[r][j]), acb(1)) + err(V * 2 * arb(2) ** (1 - N)) for j in range(2)] for r in range(2)]
        s = s + H
    return Y, Ya, steps


def main():
    Y0, Ya, nsteps = initial_Y0()
    det = Y0[0][0] * Y0[1][1] - Y0[0][1] * Y0[1][0]
    print("a-line base periods at a=-3/2 (Stage 2a): p =", Ya[0][0].str(15), " q =", Ya[0][1].str(15))
    print("Y_good(0): P =", Y0[0][0].str(25), " Q =", Y0[0][1].str(25))
    print("           P' =", Y0[1][0].str(25), " Q' =", Y0[1][1].str(25))
    print("det Y_good(0) / (8 pi i) =", (det / (8 * PI * I)).str(30))
    print("tau(0) = Q/P =", (Y0[0][1] / Y0[0][0]).str(30))
    s1 = acb(2) / 5
    gauge, Y1, v1, vr1, J1, resid = first_segment(Y0, s1, 1.5)
    print("gauge alpha =", [x.str(20) for x in gauge.alpha])
    print("gauge beta  =", [x.str(20) for x in gauge.beta])
    print("gauge consistency residual radii:", [r.str(3) for r in resid])
    P1, ims = potential(Y1, vr1, J1)
    print("P(s=2/5) =", P1.str(50), " |Im sigma| <=", arb(ims).str(3))
    start = (s1, Y1, v1, J1, gauge)
    sT = 2 / arb(3).sqrt()
    targets = {
        "AA at a=10/3, s=2/sqrt3, real path": [acb(sT)],
        "AA at a=10/3, s=2/sqrt3, detour 0.8+0.4i": [acb(arb(4) / 5, arb(2) / 5), acb(sT, arb(2) / 5), acb(sT)],
        "A at a'=-19/3, s=5i/sqrt3, via +1.6": [acb(arb(8) / 5), acb(arb(8) / 5, 5 / arb(3).sqrt()), acb(0, 5 / arb(3).sqrt())],
        "A at a'=-19/3, s=5i/sqrt3, via +1.6-i (lower)": [acb(arb(8) / 5), acb(arb(8) / 5, -5 / arb(3).sqrt()), acb(0, -5 / arb(3).sqrt())],
        "A at a'=-19/3, s=-5i/sqrt3... via -1.6": None,
    }
    results = {}
    for name, verts in targets.items():
        if verts is None:
            continue
        s, Y, v, Jt, steps = run_path(start, verts, 0.2)
        P, ims = endpoint_value(s, Y, v, Jt, gauge)
        results[name] = P
        print(f"{name}: steps {steps}  P_Xi = {P.str(55)}  |Im sigma| <= {arb(ims).str(3)}")
    # path through the second sheet: mirror the start point
    gm = Gauge(gauge.alpha, gauge.beta)
    sneg = -s1
    # by oddness v_r(-s) = -v_r(s) and Y_good even: restart at -s1
    Ym = Y1
    vm = [-vr1[k] - h_at(sneg, Ym, gm)[k] for k in range(4)]
    start2 = (sneg, Ym, vm, J1, gm)
    s, Y, v, Jt, steps = run_path(start2, [acb(-arb(8) / 5), acb(-arb(8) / 5, 5 / arb(3).sqrt()), acb(0, 5 / arb(3).sqrt())], 0.2)
    P, ims = endpoint_value(s, Y, v, Jt, gm)
    results["A at a'=-19/3 via -1.6"] = P
    print(f"A at a'=-19/3, s=5i/sqrt3, via -1.6 (other side of the cusps): steps {steps}  P_Xi = {P.str(55)}")
    return results


if __name__ == "__main__":
    main()
