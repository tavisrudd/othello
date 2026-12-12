"""Frobenius trace on the sign-isotypic piece of the middle cohomology attached to the
n-sample central skewness ordinate.

 odd n : Y_n = {sum y = sum y^3 = 0, w^2 = sum y^2} in P^{n-1};  G = S_n x <iota>, iota: w -> -w;
         character chi(sigma, iota^e) = sgn(sigma) (-1)^e   (the character of the period integrand).
 even n: B_n = {sum y = sum y^2 = sum y^3 = 0} in P^{n-2};       G = S_n, chi = sgn.

Twisted Lefschetz: tr(Frob_p | H^mid[chi]) = (1/|G|) sum_g chi(g) #Fix(g^{-1} Frob_p).  A point fixed by
sigma^{-1} Frob is a tuple (z_c in F_{p^c}) over the cycles c of sigma, with power sums = field traces.
Counts are obtained from additive characters: cubic sums S_c(s,t,u) = sum_{z in F_{p^c}} psi(Tr(s z+t z^2+u z^3))
have a degree-2 L-function (p>3, u!=0), so S_c for all c follows from S_1, S_2 (computed by brute force).
The (s,t,u)=0 term p^n cancels in the chi-weighted sum and is dropped (keeps doubles exact enough).
For n=5 the output is the trace a_p on the transcendental lattice of the K3 surface.
Replay: uv run --with numpy --with sympy python frob_isotypic.py
"""
import numpy as np
from math import factorial
from sympy.utilities.iterables import partitions
from sympy import primerange, legendre_symbol


def tables(p):
    w = np.exp(2j * np.pi * np.arange(p) / p)
    z = np.arange(p)
    s, u = np.meshgrid(z, z, indexing="ij")
    S1 = np.zeros((p, p), complex)
    for x in range(p):
        S1 += w[(s * x + u * pow(x, 3, p)) % p]
    nu = next(a for a in range(2, p) if legendre_symbol(a, p) == -1)
    S2 = np.zeros((p, p), complex)
    for a in range(p):
        for b in range(p):
            t1 = (2 * a) % p
            t3 = (2 * (a ** 3 + 3 * a * b * b * nu)) % p
            S2 += w[(s * t1 + u * t3) % p]
    return w, S1, S2


def Sc_all(p, cmax):
    """S[c][s,t,u] for c=1..cmax as complex arrays of shape (p,p,p)."""
    w, S1, S2 = tables(p)
    s, t, u = np.meshgrid(np.arange(p), np.arange(p), np.arange(p), indexing="ij")
    uinv = np.array([pow(int(x), -1, p) if x else 0 for x in range(p)])[u]
    mu = (-t * uinv * pow(3, -1, p)) % p
    sp = (3 * u * mu * mu + 2 * t * mu + s) % p
    const = (u * mu ** 3 + t * mu * mu + s * mu) % p
    e1 = -S1[sp, u]
    e2 = (S1[sp, u] ** 2 + S2[sp, u]) / 2
    P = [2 * np.ones_like(e1), e1]
    for c in range(2, cmax + 1):
        P.append(e1 * P[-1] - e2 * P[-2])
    # Gauss sums for u=0, t!=0
    G1 = np.zeros((p, p), complex)
    ss, tt = np.meshgrid(np.arange(p), np.arange(p), indexing="ij")
    for x in range(p):
        G1 += w[(ss * x + tt * x * x) % p]
    out = {}
    for c in range(1, cmax + 1):
        A = -P[c] * w[(c * const) % p]
        g = -((-G1[s, t]) ** c)
        A = np.where(u == 0, np.where(t == 0, 0.0, g), A)
        out[c] = A
    return w, out


def trace(n, p, S, w):
    odd = n % 2 == 1
    chi2 = [0] + [int(legendre_symbol(e, p)) for e in range(1, p)]
    tot = 0.0
    for lam in partitions(n):
        size = factorial(n)
        sgn = 1
        prod = np.ones((p, p, p), complex)
        for c, m in lam.items():
            size //= c ** m * factorial(m)
            sgn *= (-1) ** ((c - 1) * m)
            prod = prod * S[c] ** m
        W = prod.sum(axis=(0, 2))  # function of t
        if odd:  # sum_e chi2(e) M(e),  M(e) = p^-3 sum_t psi(-t e) W(t)
            val = complex(sum(chi2[e] * (w[(-np.arange(p) * e) % p] * W).sum() for e in range(p))) / p ** 3
        else:
            val = complex(W.sum()) / p ** 3
        assert abs(val.imag) < 1e-3 * max(1, abs(val.real)) and abs(val.real - round(val.real)) < 1e-3, (lam, val)
        tot += sgn * size * round(val.real)
    q, r = divmod(round(tot), factorial(n) * (p - 1))
    assert r == 0, (n, p, tot)
    return q


def sqfree(m):
    from sympy import factorint
    r = 1
    for q, e in factorint(m).items():
        if e % 2:
            r *= q
    return r


if __name__ == "__main__":
    import sys
    pmax = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    res = {}
    for n in (5, 6, 7, 8):
        res[n] = []
        for p in primerange(max(n + 1, 7), pmax):
            w, S = Sc_all(p, n)
            res[n].append((p, trace(n, p, S, w)))
        print("n=%d traces:" % n, res[n], flush=True)
    # n=5: weight-3 CM newform of Q(sqrt-2):  a_p = 0 (p=5,7 mod 8),  |a_p| = 2|x^2-2y^2| for p=x^2+2y^2
    ok = True
    for p, a in res[5]:
        if p % 8 in (5, 7):
            ok &= a == 0
        else:
            x, y = next((x, y) for x in range(1, p) for y in range(1, p) if x * x + 2 * y * y == p)
            ok &= abs(a) == 2 * abs(x * x - 2 * y * y)
    print("n=5 matches CM newform of Q(sqrt(-2)) up to sign:", ok)
    for n, D, wt in ((6, 30, 0), (8, 35, 1)):
        ok = True
        for p, a in res[n]:
            c = a // p ** wt
            ok &= a % p ** wt == 0
            if legendre_symbol(-D, p) == -1:
                ok &= c == 0
            else:
                m = 4 * p * p - c * c
                ok &= c != 0 and m > 0 and m % D == 0 and sqfree(m // D) == 1
        print("n=%d: trace = p^%d c_p, c_p=0 at inert primes of Q(sqrt(-%d)), 4p^2-c_p^2 = %d*square at split:" % (n, wt, D, D), ok)
    print("n=7: p, t_p=trace/p, eta=(p/7), m_p = p + eta t_p, squarefree part of m_p")
    for p, a in res[7]:
        assert a % p == 0
        t = a // p
        eta = legendre_symbol(p, 7)
        m = p + eta * t
        print("  ", p, t, eta, m, sqfree(m) if m > 0 else m, "  [other sign: %d]" % sqfree(abs(p - eta * t) or 1))
