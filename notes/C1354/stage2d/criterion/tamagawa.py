"""C1354 Stage 2d task 4: off-diagonal Tamagawa factors c_{p,l} (l != p) for Sym^n at multiplicative p.

Recipe of the heights note (arithmetic section, 'At 11 ...'): split Tate basis, tame
inertia tau: (x, y) -> (x, y + k x) with k = v_p(Delta), Frobenius lift
F: (x, y) -> (p x, y + x) (nonsplit: F -> -F), acting on Sym^n with the twist making the
free coinvariant quotient p^{-(n+1)/2}.  c_{p,l} = l-part of the gcd of the maximal minors
of [tau - 1 | p^{(n+1)/2} F_tw - p^{(n+1)/2}], i.e. [tau - 1 | F - p^{(n+1)/2}] on the lattice
Sym^n Z_l^2 with monomial basis v_i = x^{n-i} y^i (p-part discarded: l = p is the diagonal case).
The gcd also contains the order of Z_l/(F - 1) on the free coinvariant quotient y^n,
which is not torsion of the coinvariants; it is divided out (factor |eps p^0 - p^w|, eps = +-1).
Calibration: Sym^5, p = 11, k = 3, split must give 1620 (heights note): raw gcd 2154600 = 1620 * 1330,
1330 = 11^3 - 1.
Replay: uv run -q --with sympy python tamagawa.py
"""
from itertools import combinations
from math import comb, gcd
import sympy as sp


def symn(M, n):
    """Matrix of Sym^n(M) on v_i = x^{n-i} y^i, M acting by x -> M00 x + M10 y, y -> M01 x + M11 y."""
    X, Y = sp.symbols("X Y")
    out = sp.zeros(n + 1, n + 1)
    for j in range(n + 1):
        img = sp.expand((M[0][0] * X + M[1][0] * Y) ** (n - j) * (M[0][1] * X + M[1][1] * Y) ** j)
        P = sp.Poly(img, X, Y)
        for i in range(n + 1):
            out[i, j] = P.coeff_monomial(X ** (n - i) * Y ** i)
    return out


def factor_cpl(n, p, k, split):
    tau = symn([[1, k], [0, 1]], n)
    F = symn([[p, 1], [0, 1]], n) * (1 if split else -1)
    w = (n + 1) // 2
    big = (tau - sp.eye(n + 1)).row_join(F - p ** w * sp.eye(n + 1))
    g = 0
    for cols in combinations(range(2 * (n + 1)), n + 1):
        g = gcd(g, int(big.extract(list(range(n + 1)), list(cols)).det()))
    while g % p == 0:
        g //= p
    free = abs((1 if split else -1) - p ** w)
    assert g % free == 0
    c = g // free
    return g, c, sp.factorint(c)


if __name__ == "__main__":
    print("calibration Sym^5, p=11, k=3, split:", factor_cpl(5, 11, 3, True), "(heights note: 1620 = 2^2 3^4 5); fields: raw gcd, c_{p,l} (l != p), factorization")
    print("Sym^3, p=13, k=1, split   :", factor_cpl(3, 13, 1, True))
    print("Sym^3, p=3,  k=1, nonsplit:", factor_cpl(3, 3, 1, False))
    print("Sym^3, p=3,  k=1, split (control):", factor_cpl(3, 3, 1, True))
