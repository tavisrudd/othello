"""C1354 Stage 2d task 3: mixed (AB) Green potential at t = 5/2.

On the t-line, a(t) = (2t^2+5)/(t^2-1) and a'(t) = a(1/t) = -3 - a(t).  So a
path of a from -3/2 (t = i, the self-reciprocal CM fibre) to 10/3 (t = 5/2)
carries the reflected path a' = -3 - a from -3/2 to -19/3.  The second normal
function is nu_B = psi_* nu_{a'} with psi = phi^3, phi : E_{a'} -> E_a of
degree 4.  In flat Betti coordinates of E_a, v_B = Sym^3(Mh) v_{a'}, where the
integer matrix Mh of the dual isogeny phih_* : H_1(E_a) -> H_1(E_{a'})
satisfies kappa (p_a, q_a) = (p_a', q_a') Mh (found by lattice search at a
generic point, certified in balls).

Both primitives are in the canonical gauge (dv = g w da).  Along the chosen
path neither source has a pole, and at the polar points t = 0, oo only one of
the two needs a gauge, which changes L + int J by an exact term only (the
mixed U-term vanishes because F^2 is isotropic), so the canonical-gauge
expression is the potential.
    P_AB = -2 pi Im( L_AB(a) - L_AB(-3/2) + int_{-3/2}^{a} J_AB ),
    J_AB = (Q(v_A, dv_B) + Q(v_B, dv_A)) / 2,  L_AB = (Q(v_A, s_B) + Q(v_B, s_A)) / 2,
normalized to 0 at the CM fibre t = i (anchor, conditional; see report).
Initial data at a = -3/2 come from transport.py (s-line, regular gauge from
the double-conic anchor), so the imaginary flat constants are the geometric ones.

Replay: uv run -q --with python-flint==0.9.0 python mixed.py
"""
import itertools
from math import comb

from flint import acb, acb_series, arb, ctx

import transport as T
from transport import DIV, mag, err, ser, evalser, integ01, Qform, sym_coords, N, I, PI, C

POLES_A = [acb(-2), acb(-1), acb(2)]


def gfun(x):
    return C * (4 * x ** 2 + 29 * x + 34) / (x - 2)


def pm(p, q):
    r = [acb(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i + j] += x * y
    return r


def Yseries_a(c, H, Y0):
    a = [c, H]
    am2, ap1, ap2 = [c - 2, H], [c + 1, H], [c + 2, H]
    D = [4 * x for x in pm(pm(am2, ap1), ap2)]
    p11 = [-3 * x for x in pm(a, ap2)]
    sq = pm(am2, ap2)
    p21 = [-x for x in pm(sq, sq)]
    p22 = [3 * x for x in pm(a, ap2)]
    A = [[[H * x for x in p11], [H]], [[H * x for x in p21], [H * x for x in p22]]]
    s_ = [[[Y0[r][j]] for j in range(2)] for r in range(2)]
    for n in range(N - 1):
        for j in range(2):
            new = []
            for r in range(2):
                tot = acb(0)
                for k2 in range(2):
                    poly = A[r][k2]
                    for k in range(min(n, len(poly) - 1) + 1):
                        tot += poly[k] * s_[k2][j][n - k]
                for k in range(1, min(n + 1, len(D) - 1) + 1):
                    tot -= D[k] * (n - k + 1) * s_[r][j][n - k + 1]
                new.append(tot / ((n + 1) * D[0]))
            for r in range(2):
                s_[r][j].append(new[r])
    return [[ser(s_[r][j]) for j in range(2)] for r in range(2)]


def bounds_a(c, H):
    """Weighted (diag(1, mu)) row-sum bound of the a-line connection on |tau| <= 2, and sup |g|."""
    rad = mag(H) * 2
    gaps = [abs(c - p).abs_lower() - rad for p in POLES_A]
    assert all(g > 0 for g in gaps), (c, H)
    amax = mag(c) + rad
    Dlow = 4 * gaps[0] * gaps[1] * gaps[2]
    mu = 1 / (amax + 2) ** 2
    a11 = 3 * amax * (amax + 2) / Dlow
    a12 = 1 / Dlow
    a21 = (amax + 2) ** 4 / Dlow
    B = max(a11 + a12 / mu, mu * a21 + a11)
    gsup = mag(C) * (4 * amax ** 2 + 29 * amax + 34) / gaps[2]
    return B, gsup, mu


def Vbound(Y, H, B, mu):
    init = max(mag(Y[0][0]) + mag(Y[0][1]), mu * (mag(Y[1][0]) + mag(Y[1][1])))
    return init * (2 * mag(H) * B).exp()


def Tmat(M):
    """c[k][j]: coefficient of X^{3-j} Y^j in (m11 X + m21 Y)^{3-k} (m12 X + m22 Y)^k."""
    (m11, m12), (m21, m22) = M
    out = []
    for k in range(4):
        row = [0] * 4
        for bits in range(8):
            ys = [(bits >> i) & 1 for i in range(3)]
            coef = 1
            jy = 0
            for pos, y in enumerate(ys):
                first = pos < 3 - k
                if first:
                    coef *= (m21 if y else m11)
                else:
                    coef *= (m22 if y else m12)
                jy += y
            row[jy] += coef
        out.append(row)
    return out


def apply(Tm, v):
    return [sum((Tm[k][j] * v[j] for j in range(4)), v[0] * 0) for k in range(4)]


def pair_step(c, H, Ya, va, Yb, vb, Tm):
    """Advance a over [c, c+H] and a' = -3-a over [-3-c, -3-c-H]."""
    cb = -3 - c
    B1, g1, mu1 = bounds_a(c, H)
    B2, g2, mu2 = bounds_a(cb, -H)
    Sa = Yseries_a(c, H, Ya)
    Sb = Yseries_a(cb, -H, Yb)
    aS = ser([c, H]); bS = ser([cb, -H])
    wa = [Sa[0][0] ** (3 - k) * Sa[0][1] ** k for k in range(4)]
    wb = [Sb[0][0] ** (3 - k) * Sb[0][1] ** k for k in range(4)]
    ga = C * (4 * aS ** 2 + 29 * aS + 34) / (aS - 2) * H
    gb = C * (4 * bS ** 2 + 29 * bS + 34) / (bS - 2) * (-H)
    dva = [ga * x for x in wa]
    dvap = [gb * x for x in wb]
    vA = [ser([va[k]]) + dva[k].integral() for k in range(4)]
    vAp = [ser([vb[k]]) + dvap[k].integral() for k in range(4)]
    vB = apply(Tm, vAp)
    dvB = apply(Tm, dvap)
    J = (Qform(vA, dvB) + Qform(vB, dva)) / 2
    # majorants on |tau| <= 2
    Va = Vbound(Ya, H, B1, mu1)
    Vb = Vbound(Yb, H, B2, mu2)
    Md_a = mag(H) * g1 * Va ** 3
    Md_b = mag(H) * g2 * Vb ** 3
    Tn = max(sum(abs(x) for x in row) for row in Tm)
    Mva = max(mag(x) for x in va) + 2 * Md_a
    Mvb = Tn * (max(mag(x) for x in vb) + 2 * Md_b)
    MJ = 8 * (Mva * Tn * Md_b + Mvb * Md_a)
    tail = 2 * arb(2) ** (1 - N)
    tailJ = 2 * arb(2) ** (3 - N)
    Ya1 = [[evalser(Sa[r][j], acb(1)) + err(Va * tail / (mu1 if r else 1)) for j in range(2)] for r in range(2)]
    Yb1 = [[evalser(Sb[r][j], acb(1)) + err(Vb * tail / (mu2 if r else 1)) for j in range(2)] for r in range(2)]
    va1 = [evalser(vA[k], acb(1)) + err(Mva * tail) for k in range(4)]
    vb1 = [evalser(vAp[k], acb(1)) + err((Mvb / Tn) * tail) for k in range(4)]
    Ji = integ01(ser(J.coeffs()[:N - 2])) + err(MJ * tailJ)
    return Ya1, va1, Yb1, vb1, Ji


def run_pair(state, verts, maxh=0.2):
    a, Ya, va, Yb, vb, Jt, Tm = state
    allp = POLES_A + [acb(-5), acb(-1), acb(-2)]
    for e in verts:
        while True:
            dist = min(min(abs(a - p).abs_lower() for p in POLES_A), min(abs(-3 - a - p).abs_lower() for p in POLES_A))
            hmax = min(float(dist) / DIV, maxh)
            seg = e - a
            if float(mag(seg)) <= hmax:
                H, last = seg, True
            else:
                H = seg * (arb(hmax) / mag(seg)); H = acb(H.real.mid(), H.imag.mid()); last = False
            Ya, va, Yb, vb, J = pair_step(a, H, Ya, va, Yb, vb, Tm)
            Jt += J
            if last:
                a = e
                break
            a = a + H
    return (a, Ya, va, Yb, vb, Jt, Tm)


def sigma(Y, v):
    w = (Y[0][0], Y[0][1])
    wb = (w[0].conjugate(), w[1].conjugate())
    cols = [sym_coords(w, w, w), sym_coords(w, w, wb), sym_coords(w, wb, wb), sym_coords(wb, wb, wb)]
    from flint import acb_mat
    M = acb_mat([[cols[j][k] for j in range(4)] for k in range(4)])
    y = M.solve(acb_mat([[v[k] - v[k].conjugate()] for k in range(4)]))
    f = [y[0, 0] * cols[0][k] + y[1, 0] * cols[1][k] for k in range(4)]
    s = [v[k] - f[k] for k in range(4)]
    return s, max(mag(x.imag) for x in s)


def Lmixed(state):
    a, Ya, va, Yb, vb, Jt, Tm = state
    vB = apply(Tm, vb)
    sA, e1 = sigma(Ya, va)
    sB, e2 = sigma(Ya, vB)
    return (Qform(va, sB) + Qform(vB, sA)) / 2, max(e1, e2)


def LAA(Y, v):
    s, e = sigma(Y, v)
    return Qform(v, s)


def find_isogeny(Ya, Yb):
    """Integer Mh, |entries| <= 12, with kappa (p_a, q_a) = (p_b, q_b) Mh, det Mh = 4."""
    pa, qa = complex(Ya[0][0].mid()), complex(Ya[0][1].mid())
    pb, qb = complex(Yb[0][0].mid()), complex(Yb[0][1].mid())
    found = []
    rng = range(-12, 13)
    for m11, m21 in itertools.product(rng, rng):
        if m11 == 0 and m21 == 0:
            continue
        kap = (m11 * pb + m21 * qb) / pa
        z = kap * qa  # = m12 pb + m22 qb
        det = (pb.conjugate() * qb).imag
        m12 = ((z * qb.conjugate()).imag) / ((pb * qb.conjugate()).imag)
        m22 = ((z * pb.conjugate()).imag) / ((qb * pb.conjugate()).imag)
        if abs(m12 - round(m12)) < 1e-12 and abs(m22 - round(m22)) < 1e-12:
            M = ((m11, int(round(m12))), (m21, int(round(m22))))
            if M[0][0] * M[1][1] - M[0][1] * M[1][0] == 4:
                found.append((M, kap))
    return found


def main():
    Y0, _, _ = T.initial_Y0()
    s1 = acb(2) / 5
    gauge, Y1, v1, vr1, J1, _ = T.first_segment(Y0, s1, 1.5)
    sCM = acb(0, (arb(7) / 2).sqrt())
    # path in the right half s-plane to s = i sqrt(7/2) (a = -3/2), approaching from the right
    s, Y, v, Jt, steps = T.run_path((s1, Y1, v1, J1, gauge), [acb(1), acb(1, (arb(7) / 2).sqrt()), sCM], 0.2)
    P_A_cm, _ = T.endpoint_value(s, Y, v, Jt, gauge)
    print("AA potential (Xi) at the CM fibre a=-3/2 (s = i sqrt(7/2)):", P_A_cm.str(45))
    # canonical-gauge data at a = -3/2: v (original gauge) and Y_a = diag(1/s, s) Y_good
    Ya = [[Y[0][0] / s, Y[0][1] / s], [Y[1][0] * s, Y[1][1] * s]]
    va = list(v)
    det = Ya[0][0] * Ya[1][1] - Ya[0][1] * Ya[1][0]
    print("det Y_a(-3/2)/(8 pi i) =", (det / (8 * PI * I)).str(20), " tau =", (Ya[0][1] / Ya[0][0]).str(20))
    # isogeny at a generic nearby point: transport both copies to a = -3/2 + 0.3 i (a' = -3/2 - 0.3 i)
    Tid = Tmat(((1, 0), (0, 1)))
    st = (acb(-3) / 2, Ya, va, Ya, va, acb(0), Tid)
    probe = run_pair(st, [acb(-1.5, 0.3)])
    cands = find_isogeny(probe[1], probe[3])
    print("degree-4 lattice maps at a=-3/2+0.3i (Mh, kappa):", [(M, complex(round(k.real, 12), round(k.imag, 12))) for M, k in cands])
    # also at the CM point itself
    candsCM = find_isogeny(Ya, Ya)
    print("degree-4 endomorphisms at a=-3/2 (count):", len(candsCM), " kappas:", sorted({(round(k.real, 9), round(k.imag, 9)) for _, k in candsCM}))
    assert len({tuple(map(tuple, M)) for M, _ in cands}) >= 1
    M, kap = cands[0]
    # certify kappa relation in balls at the probe point
    a1, Ya1, _, Yb1, _, _, _ = probe
    kb = (M[0][0] * Yb1[0][0] + M[1][0] * Yb1[0][1]) / Ya1[0][0]
    chk = kb * Ya1[0][1] - (M[0][1] * Yb1[0][0] + M[1][1] * Yb1[0][1])
    print("Mh =", M, " kappa(-3/2+0.3i) =", kb.str(25), " relation residual contains 0:", chk.contains(0), mag(chk).str(3))
    Tm = Tmat(M)
    st = (acb(-3) / 2, Ya, va, Ya, va, acb(0), Tm)
    L0, e0 = Lmixed(st)
    kcm = (M[0][0] * Ya[0][0] + M[1][0] * Ya[0][1]) / Ya[0][0]
    print("kappa at the CM fibre:", kcm.str(25))
    out = {}
    routes = {
        "AB at t=5/2 (a=10/3), path via -3/2+1.5i, 10/3+1.5i": [acb(-1.5, 1.5), acb(arb(10) / 3, arb(3) / 2), acb(arb(10) / 3)],
        "AB at t=5/2 (a=10/3), path via -3/2+0.7i, 0+0.7i, 10/3+0.7i": [acb(-1.5, 0.7), acb(0, 0.7), acb(arb(10) / 3, arb(7) / 10), acb(arb(10) / 3)],
        "AB on the arc |t|=1: a=-3/2+0.5i": [acb(-1.5, 0.5)],
        "AB on the arc |t|=1: a=-3/2+2i": [acb(-1.5, 2)],
        "AB at a=-3/2-1i (lower arc)": [acb(-1.5, -1)],
    }
    for name, verts in routes.items():
        stt = run_pair(st, verts)
        L1, e1 = Lmixed(stt)
        P = -2 * PI * (L1 - L0 + stt[5]).imag
        out[name] = P
        print(f"{name}: P_AB(Xi,Xi') = {P.str(45)}  (|Im sigma| <= {arb(max(e0, e1)).str(3)})")
        # BB check: 64 * P_A(a') consistency is structural; report the BB value from the pair
        if "10/3" in name:
            a, Ya_, va_, Yb_, vb_, Jt_, Tm_ = stt
            vB = apply(Tm_, vb_)
            print("   |kappa^3| check at end:", ((Tm_[0][0] * Yb_[0][0] ** 3 + Tm_[0][1] * Yb_[0][0] ** 2 * Yb_[0][1]
                                               + Tm_[0][2] * Yb_[0][0] * Yb_[0][1] ** 2 + Tm_[0][3] * Yb_[0][1] ** 3) / Ya_[0][0] ** 3).str(20))
    return out


if __name__ == "__main__":
    main()
