"""Search: is d_5 = (algebraic) * pi^j * prod_a Gamma(a/D)^{chi_D(a) w/(2h)} for an imaginary quadratic
discriminant -D?  Tests whether (ratio)^m is a rational of small height for m | 24, j in [-3,3].
Replay: uv run --with mpmath --with sympy python cs_fit.py
"""
from mpmath import mp, mpf, gamma, pi, identify, log
from sympy import kronecker_symbol, factorint
from math import gcd

mp.dps = 80
d5 = mpf("0.6061151963646198004931859028551008171470181997281368189242760145581490987408479329")


def is_fund(D):  # -D fundamental
    d = -D
    if d % 4 == 1:
        return all(e == 1 for e in factorint(D).values())
    if d % 4 == 0:
        m = d // 4
        return m % 4 in (2, 3) and all(e == 1 for e in factorint(abs(m)).values())
    return False


def classno(D):  # reduced forms of disc -D
    h = 0
    b = D % 2
    while 3 * b * b <= D:
        q = (b * b + D) // 4
        a = max(b, 1)
        while a * a <= q:
            if q % a == 0:
                c = q // a
                if gcd(gcd(a, b), c) == 1:
                    h += 1 if (b == 0 or a == b or a == c) else 2
            a += 1
        b += 2
    return h


def ratapprox(x, maxden=10**9):
    # continued fraction; return (p,q,err)
    from mpmath import floor
    p0, q0, p1, q1 = 0, 1, 1, 0
    y = x
    for _ in range(60):
        a = int(floor(y))
        p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
        if q1 > maxden or p1 > maxden:
            return None
        if p1 >= 1 and abs(x - mpf(p1) / q1) < abs(x) * mpf(10) ** (-45):
            return p1, q1
        if y == a:
            return None
        y = 1 / (y - a)
    return None


hits = []
for D in range(3, 1300):
    if not is_fund(D):
        continue
    h = classno(D)
    w = 6 if D == 3 else 4 if D == 4 else 2
    lp = sum(kronecker_symbol(-D, a) * log(gamma(mpf(a) / D)) for a in range(1, D))
    for j in range(-3, 4):
        lr = log(d5) - (mpf(w) / (2 * h)) * lp - j * log(pi)
        for m in (1, 2, 4, 8, 12, 24):
            r = ratapprox(mp.exp(m * lr))
            if r:
                hits.append((D, h, j, m, r))
                break
for x in hits:
    print("D=%d h=%d  pi^%d  ratio^%d = %d/%d" % (x[0], x[1], x[2], x[3], x[4][0], x[4][1]))
print("hits:", len(hits))
