"""C1446 follow-up: the disk form of the central density.

On the unit sphere of H_5 use orthonormal coordinates a=(x1-x2)/sqrt2, b=(x3-x4)/sqrt2,
c=(x1+x2-x3-x4)/2, d=(x1+x2+x3+x4-4x5)/sqrt20. Then (2 sqrt5/3) p3 = G cos(2phi) + H with
a+ib = r e^{i phi}, r^2 = 1-c^2-d^2, G = sqrt5 c (1-c^2-d^2), H = d (1-2d^2); the measure on S^3 is
dc dd dphi. Integrating phi gives
   d5 = (2/(3 pi^2)) J2,   J2 = iint_{c^2+d^2<1, |G|>|H|} dc dd / sqrt(G^2 - H^2).
Conjecture 3 is equivalent to J2 = 6 int_0^1 K(k)/sqrt(1+k) dk (and to d5 = 16 int_0^inf f(iy) dy).
Replay: uv run --with mpmath python disk_check.py > disk_check.out
"""
from mpmath import mp, mpf, sqrt, pi, quad, polyroots, gamma, nstr, ellipk

mp.dps = 25
s5 = sqrt(5)


def inner(c):
    R = sqrt(1 - c * c)
    # G^2 - H^2 as a polynomial in d (degree 6); coefficients highest first
    # G = s5 c (1 - c^2) - s5 c d^2 ;  H = d - 2 d^3
    g0, g2 = s5 * c * (1 - c * c), -s5 * c
    # G^2 = g2^2 d^4 + 2 g0 g2 d^2 + g0^2 ; H^2 = 4 d^6 - 4 d^4 + d^2
    rts = []
    for sg in (1, -1):  # G - sg*H as a cubic in d
        cub = [2 * sg, -s5 * c, -sg, g0]
        rts += [r.real for r in polyroots(cub, maxsteps=500, extraprec=100) if abs(r.imag) < mpf(10)**-12 and -R < r.real < R]
    rts = sorted(rts)
    F = lambda d: (g0 + g2 * d * d)**2 - (d - 2 * d**3)**2
    pts = [-R] + rts + [R]
    tot = mpf(0)
    for lo, hi in zip(pts[:-1], pts[1:]):
        if F((lo + hi) / 2) > 0:
            tot += quad(lambda d: 1 / sqrt(abs(F(d))) if F(d) != 0 else mpf(0), [lo, hi])
    return tot


from mpmath import findroot
# c where a cubic G -/+ H acquires a double root in d: -640c^6+1000c^4-355c^2+8 = 0; plus the base points
disc = lambda c: -640 * c**6 + 1000 * c**4 - 355 * c**2 + 8
k1, k2 = findroot(disc, mpf('0.1554')), findroot(disc, mpf('0.70496'))
J2 = 2 * quad(inner, [0, k1, mpf(1) / 2, k2, 1 / sqrt(2), 1]).real  # even in c
D = gamma(mpf(1) / 8) * gamma(mpf(3) / 8) / (6 * pi * gamma(mpf(5) / 8) * gamma(mpf(7) / 8))
R = quad(lambda k: ellipk(k * k) / sqrt(1 + k), [0, mpf(1) / 2, 1])
print("J2                 =", nstr(J2, 18))
print("2 J2/(3 pi^2) - D  =", nstr(2 * J2 / (3 * pi**2) - D, 3))
print("J2 - 6 R           =", nstr(J2 - 6 * R, 3))
