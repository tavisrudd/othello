"""C1446: exact even moments of f5 = p3 on the unit sphere of H_5 and the order-2 recurrence.

mu_k = E[f5^(2k)] (uniform measure on S^3 in the sum-zero hyperplane), computed exactly from the
Geary splitting f5 = cos^3(al) f4 + (3/sqrt20) sin(al) cos(2al) with f4 = 3 u1 u2 u3 on S^2,
al ~ cos^2(al) on (-pi/2, pi/2), independent of f4. Checks mu_1 = 3/40 and mu_2 = 81/5600
(Lawford Table 2: E S^2 = 3/8, E S^4 = 81/224 with S = sqrt5 f5), then verifies
  (k+2)(3k+5)(3k+7)/9 mu_{k+2} - (2k+3)(29k^2+87k+66)/120 mu_{k+1} + 3(k+1)(2k+1)(2k+3)/800 mu_k = 0
exactly for 0 <= k <= N-3. The recurrence was found by linear algebra on these moments (order 2,
degree 3 is the smallest pair with a nonzero kernel; kernel dimension 1). It is verified, not proved.
Replay: uv run python moment_recurrence.py 200 > moment_recurrence.out   (about 3 minutes)
"""
import sys
from fractions import Fraction as Fr
from math import comb

N = int(sys.argv[1]) if len(sys.argv) > 1 else 200


def dfact(n):
    r = 1
    while n > 1:
        r *= n
        n -= 2
    return r


def Ef4(j):  # E[(3 u1 u2 u3)^j], j even, uniform on S^2
    return Fr(3**j * dfact(j - 1)**3, dfact(3 * j + 1))


def Ecs(p, q):  # E[cos^p sin^q] under density proportional to cos^2 on (-pi/2, pi/2); p, q even
    return Fr(dfact(p + 1) * dfact(q - 1), dfact(p + q + 2)) * 2


def mu(k):
    tot = Fr(0)
    for j in range(0, 2 * k + 1, 2):
        m = 2 * k - j
        e = sum(comb(m, i) * (-1)**i * Ecs(3 * j + 2 * (m - i), m + 2 * i) for i in range(m + 1))
        tot += comb(2 * k, j) * Ef4(j) * Fr(9, 20)**(m // 2) * e
    return tot


ms = [mu(k) for k in range(N)]
assert ms[0] == 1 and ms[1] == Fr(3, 40) and ms[2] == Fr(81, 5600)
P0 = lambda k: Fr(3 * (k + 1) * (2 * k + 1) * (2 * k + 3), 800)
P1 = lambda k: Fr(-(2 * k + 3) * (29 * k * k + 87 * k + 66), 120)
P2 = lambda k: Fr((k + 2) * (3 * k + 5) * (3 * k + 7), 9)
bad = [k for k in range(N - 2) if P0(k) * ms[k] + P1(k) * ms[k + 1] + P2(k) * ms[k + 2] != 0]
print("moments computed: k = 0..%d" % (N - 1))
print("mu_0..mu_4 =", [str(x) for x in ms[:5]])
print("recurrence violations for 0 <= k <= %d: %d" % (N - 3, len(bad)))
print("characteristic roots 9/20 (= max f5^2) and 1/30 (= saddle value f5^2)")
