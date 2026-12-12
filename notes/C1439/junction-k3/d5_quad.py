"""High-precision central ordinate d_5 = f_G(0) of sample skewness, five iid normals.

Method (Geary-type one-step recurrence, derived in the report):
  f_4 = 3 u1 u2 u3 on S^2 (orthonormal coordinates on the sum-zero hyperplane), with density
    p_4(v) = (2/(3 pi)) K(k) / sqrt((t3-t1) t2),  k'^2 = t1 (t3-t2) / ((t3-t1) t2),
  t1<t2<1<t3 the roots of t(1-t)^2 = 4 v^2/9;
  p_5(0) = (4/pi) int_0^{tau_max} p_4(h(tau)) dtau/sqrt(1+tau^2), h = 3 tau (1-tau^2)/sqrt(20);
  d_5 = p_5(0)/sqrt(5).
Replay: uv run --with mpmath python d5_quad.py [digits]
"""
import sys
from mpmath import mp, mpf, sqrt, pi, agm, quad, findroot, gamma, log

mp.dps = int(sys.argv[1]) if len(sys.argv) > 1 else 50


def roots(v):
    """t1<t2<1<t3 with t(1-t)^2 = c = 4v^2/9; Newton for t1 (stable for tiny c), quadratic for the rest."""
    c = min(4 * v * v / 9, mpf(4) / 27)
    t = c
    for _ in range(200):
        F = t * (1 - t) ** 2 - c
        dF = (1 - t) * (1 - 3 * t)
        if dF <= 0:
            t = mpf(1) / 3
            break
        tn = t - F / dF
        if abs(tn - t) <= abs(t) * mpf(10) ** (-mp.dps + 2):
            t = tn
            break
        t = tn
    t1 = min(t, mpf(1) / 3)
    r = sqrt(t1 * (4 - 3 * t1))
    return t1, (2 - t1 - r) / 2, (2 - t1 + r) / 2, r


def p4(v):
    v = abs(v)
    if v == 0:
        return mpf(0)  # measure-zero node; integrable log singularity
    t1, t2, t3, r = roots(v)
    kp = sqrt(t1 * r / ((t3 - t1) * t2))  # complementary modulus, computed without cancellation
    K = pi / (2 * agm(1, kp))
    return 2 / (3 * pi) * K / sqrt((t3 - t1) * t2)


def p4_direct(v):
    """independent of the elliptic reduction: (1/pi) int_{A>|v|} dz / sqrt(A^2-v^2), A=(3/2) z (1-z^2)."""
    v = abs(v)
    t1, t2, _, _ = roots(v)
    z1, z2 = sqrt(t1), sqrt(t2)
    A = lambda z: mpf(3) / 2 * z * (1 - z * z)
    return quad(lambda z: 1 / sqrt(A(z) ** 2 - v * v), [z1, (z1 + z2) / 2, z2]) / pi


def h(tau):
    return 3 * tau * (1 - tau * tau) / sqrt(mpf(20))


def main():
    tmax = findroot(lambda t: 3 * t * (t * t - 1) / sqrt(mpf(20)) - 1 / sqrt(mpf(3)), mpf("1.35"))
    g = lambda tau: p4(h(tau)) / sqrt(1 + tau * tau)
    pts = [0, 1 / sqrt(mpf(3)), 1, (1 + tmax) / 2, tmax]
    p50 = 4 / pi * quad(g, pts)
    mp.dps -= 8
    print("digits", mp.dps)
    print("p4 check (elliptic vs direct) at v=0.3:", mp.nstr(p4(mpf("0.3")) - p4_direct(mpf("0.3")), 5))
    print("int p4 =", mp.nstr(2 * quad(p4, [0, mpf(1) / 4, 1 / sqrt(mpf(3))]), 25))
    print("tau_max =", mp.nstr(tmax, 30))
    print("p_5(0) =", p50)
    d5 = p50 / sqrt(mpf(5))
    print("d_5    =", d5)
    cf = gamma(mpf(1) / 8) * gamma(mpf(3) / 8) / (6 * pi * gamma(mpf(5) / 8) * gamma(mpf(7) / 8))
    print("closed =", cf, "  [Gamma(1/8)Gamma(3/8)/(6 pi Gamma(5/8)Gamma(7/8))]")
    print("d_5 - closed = %s" % mp.nstr(d5 - cf, 5))
    print("tau_max - sqrt(5/3) = %s" % mp.nstr(tmax - sqrt(mpf(5) / 3), 5))
    v = mpf(10) ** -12
    print("n=4 log law: p4(v) + ln(v)/pi at v=1e-12, 1e-24: %s %s" % (mp.nstr(p4(v) + log(v) / pi, 12), mp.nstr(p4(v * v) + log(v * v) / pi, 12)))


main()
