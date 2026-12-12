"""C1446 independent high-precision replay of d5 (different method from C1439's Geary quadrature).

Replay: uv run --with mpmath python d5_replay.py [digits] > d5_replay.out

Quantities (all compared with the Gamma closed form
  D = Gamma(1/8)Gamma(3/8) / (6 pi Gamma(5/8)Gamma(7/8))):
 (A) discriminant route  d5 = (20/pi^2) T,  T = (pi/sqrt2) int_0^{1/4} F(X(u)) du / sqrt(q(u)),
     q = 500u^2-225u+27, 1-X = (5u-1)^2(9-20u)^3/q^2, F = 2F1(1/4,3/4;1;.) evaluated by AGM.
 (A') same T as the raw double integral int_0^{1/16} db int dc / sqrt(Disc) with the inner
     integral done by AGM (no hypergeometric transformation).
 (B) Rogers-Wan-Zucker integral  (4/pi^2) int_0^1 K(k) dk / sqrt(1+k)  (K with modulus k).
 (C) L(f,1) of f = eta(z)^2 eta(2z) eta(4z) eta(8z)^2 by the Mellin/functional-equation series;
     test d5 = 8 L(f,1)/pi and L(f,2) = Gamma(1/8)^2 Gamma(3/8)^2/(192 pi).
 (D) Landen form 16(sqrt2-1) K(sqrt2-1)^2 / (3 pi^2).
"""
import sys
from mpmath import mp, mpf, sqrt, pi, agm, quad, gamma, gammainc, ellipk, nstr

dig = int(sys.argv[1]) if len(sys.argv) > 1 else 60
mp.dps = dig + 15


def F4_1m(om):
    """2F1(1/4,3/4;1;1-om), 0<om<=1, via 2F1(1/4,3/4;1;4r/(1+r)^2) = sqrt(1+r) 2F1(1/2,1/2;1;r)."""
    s = sqrt(om)
    r = (1 - s) / (1 + s)
    return sqrt(1 + r) / agm(1, sqrt(2 * s / (1 + s)))


q = lambda u: 500 * u**2 - 225 * u + 27
om = lambda u: (5 * u - 1)**2 * (9 - 20 * u)**3 / q(u)**2
TA = pi / sqrt(2) * quad(lambda u: F4_1m(om(u)) / sqrt(q(u)), [0, mpf(1) / 10, mpf(1) / 5, mpf(9) / 40, mpf(1) / 4])


def inner(b):
    # Disc = 3125 c^4 + beta c^2 + gamma, a = -1/2; roots C_- < C_+ in C = c^2
    beta = -(mpf(27) / 8) + mpf(225) / 2 * b - 1000 * b * b
    gam = b**3 * (1 - 16 * b)**2
    u = 4 * b
    sd = abs(5 * u - 1) * (9 - 20 * u)**mpf(1.5) / 8  # sqrt(beta^2 - 4*3125*gamma), exact factorisation
    if sd == 0:
        return mpf(0)  # measure-zero node (logarithmic, integrable)
    Cp = (-beta + sd) / (2 * 3125)
    # int_{-sqrt Cm}^{sqrt Cm} dc / sqrt(3125 (Cp-c^2)(Cm-c^2)) = 2 K(sqrt(Cm/Cp)) / sqrt(3125 Cp)
    kp = sqrt(sd / (3125 * Cp))  # complementary modulus, sqrt(1 - Cm/Cp)
    return 2 * (pi / (2 * agm(1, kp))) / sqrt(3125 * Cp)


TAp = quad(inner, [0, mpf(1) / 40, mpf(1) / 20, mpf(9) / 160, mpf(1) / 16])

RWZ = quad(lambda k: ellipk(k * k) / sqrt(1 + k), [0, mpf(1) / 2, 1])

# (C) L-values of the CM newform
M = int(dig * 1.2) + 60
c = [0] * (M + 1)
c[0] = 1
for m, e in [(1, 2), (2, 1), (4, 1), (8, 2)]:
    for _ in range(e):
        for k in range(1, M // m + 1):
            for i in range(M, m * k - 1, -1):
                c[i] -= c[i - m * k]
a = [0] * (M + 1)
for i in range(M):  # eta-quotient has q-order (2+2+4+16)/24 = 1
    a[i + 1] = c[i]
assert a[1:12] == [1, -2, -2, 4, 0, 4, 0, -8, -5, 0, 14]


def Lam(s, N=8, k=3):
    y0 = 1 / sqrt(N)
    tot = mpf(0)
    for n in range(1, M + 1):
        if a[n]:
            t = 2 * pi * n
            tot += a[n] * (gammainc(s, t * y0) / t**s + N**(mpf(k) / 2 - s) * gammainc(k - s, t * y0) / t**(k - s))
    return tot


L1 = Lam(1) * 2 * pi
L2 = Lam(2) * (2 * pi)**2
G = gamma(mpf(1) / 8) * gamma(mpf(3) / 8)
Dcf = G / (6 * pi * gamma(mpf(5) / 8) * gamma(mpf(7) / 8))
k2 = sqrt(2) - 1
Dl = 16 * k2 * ellipk(k2 * k2)**2 / (3 * pi**2)

mp.dps = dig
print("digits", dig)
print("closed form D            =", +Dcf)
for name, v in [("(A)  20 T/pi^2 (u-integral)", 20 * TA / pi**2),
                ("(A') 20 T/pi^2 (b,c double)", 20 * TAp / pi**2),
                ("(B)  (4/pi^2) int K/sqrt(1+k)", 4 * RWZ / pi**2),
                ("(C)  8 L(f,1)/pi", 8 * L1 / pi),
                ("(D)  16(s2-1)K^2/(3pi^2)", Dl)]:
    print("%-32s diff = %s" % (name, nstr(v - Dcf, 3)))
print("L(f,2) - G^2/(192 pi)            diff =", nstr(L2 - G**2 / (192 * pi), 3))
print("L(f,2) - (pi/sqrt2) L(f,1)       diff =", nstr(L2 - pi / sqrt(2) * L1, 3))
