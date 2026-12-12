"""C1446 Mellin cross-check of d5 through the moment recurrence at k = -1/2.

If the guessed recurrence (moment_recurrence.py) holds, the density p of f5 on S^3 satisfies
  3 p(0)/400 = (119/240) E|f5| - (77/24) E|f5|^3 ,   d5 = p(0)/sqrt5.
E|f5|^s is computed here from the Geary splitting f5 = cos^3(al) x + (3/sqrt20) sin(al) cos(2 al),
x ~ McKay density p4(x) = 2F1(1/3,2/3;1;1-3x^2)/sqrt3 on |x|<1/sqrt3, al ~ (2/pi) cos^2(al) on (-pi/2,pi/2).
Replay: uv run --with mpmath python mellin_check.py > mellin_check.out   (a few minutes)
"""
from mpmath import mp, mpf, sqrt, pi, cos, sin, quad, hyp2f1, gamma, nstr

mp.dps = 20
r3 = 1 / sqrt(3)
from mpmath import log


def p4(x):
    z = 1 - 3 * x * x
    if z == 1:  # |x| below working precision: leading log law p4 = log(3/|x|)/pi + O(x^2 log x)
        return log(3 / abs(x)) / pi
    return hyp2f1(mpf(1) / 3, mpf(2) / 3, 1, z) / sqrt(3)


def Eabs(s):
    def outer(al):
        c = cos(al)
        g = 3 / sqrt(20) * sin(al) * cos(2 * al)
        x0 = -g / c**3
        pts = sorted(set([-r3, mpf(0), r3] + ([x0] if -r3 < x0 < r3 else [])))
        inner = quad(lambda x: p4(x) * abs(c**3 * x + g)**s, pts)
        return 2 / pi * c * c * inner
    # inner integrand symmetric under (al,x)->(-al,-x): integrate al over (0,pi/2) and double
    return 2 * quad(outer, [0, pi / 6, pi / 4, pi / 3, pi / 2])


E1, E3 = Eabs(1), Eabs(3)
p0 = (400 / mpf(3)) * (mpf(119) / 240 * E1 - mpf(77) / 24 * E3)
D = gamma(mpf(1) / 8) * gamma(mpf(3) / 8) / (6 * pi * gamma(mpf(5) / 8) * gamma(mpf(7) / 8))
print("E|f5|   =", nstr(E1, 15))
print("E|f5|^3 =", nstr(E3, 15))
print("E f5^2 (exact 3/40) check:", nstr(Eabs(2) - mpf(3) / 40, 3))
print("p(0)/sqrt5 from recurrence =", nstr(p0 / sqrt(5), 15))
print("closed form D              =", nstr(D, 15))
print("difference                 =", nstr(p0 / sqrt(5) - D, 3))
