#!/usr/bin/env python3
"""genera.py (Python route; genera.rs is the Ergodis route to the same output).

For each prime 5 <= l <= 61, the genera of X_0(l), X_sp^+(l), X_ns^+(l) computed directly from
the permutation action of SL_2(F_l) (through PSL_2) on the cosets of the group, realised as
  X_0    : P^1(F_l)                                   (stabiliser: Borel)
  X_sp^+ : unordered pairs of distinct points of P^1(F_l) (stabiliser: normaliser of split Cartan)
  X_ns^+ : conjugate pairs {z, z^l}, z in P^1(F_{l^2}) - P^1(F_l) (stabiliser: normaliser of
           non-split Cartan)
with d = number of points, e2 = fixed points of S = [[0,-1],[1,0]], e3 = fixed points of
ST = [[0,-1],[1,1]], einf = number of orbits of T = [[1,1],[0,1]], and
12 g = 12 + d - 3 e2 - 4 e3 - 6 einf (Riemann-Hurwitz over X(1)).
Each is compared with the closed formulas of Rebolledo and Wuthrich, arXiv:1402.3498,
Proposition 13 (X_ns^+), and the X_0, X_sp^+ formulas quoted after it. Standard library only; deterministic output.
"""
import json

PRIMES = [p for p in range(5, 62) if all(p % q for q in range(2, p))]


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def formula(p):
    e1, e3 = legendre(-1, p), legendre(-3, p)
    g0 = (p - 6 - 3 * e1 - 4 * e3)
    gsp = (p * p - 8 * p + 11 - 4 * e3)
    gns = (p * p - 10 * p + 23 + 6 * e1 + 4 * e3)
    assert g0 % 12 == 0 and gsp % 24 == 0 and gns % 24 == 0
    return g0 // 12, gsp // 24, gns // 24


def p1_points(p):
    # (x:1) for x in F_p, and infinity as None
    return [None] + list(range(p))


def moebius_p1(m, z, p):
    a, b, c, d = m
    if z is None:
        num, den = a, c
    else:
        num, den = (a * z + b) % p, (c * z + d) % p
    if den % p == 0:
        return None
    return num * pow(den, p - 2, p) % p


def fp2(p):
    # F_{p^2} = F_p[r]/(r^2 - n) with n the least non-residue
    n = next(x for x in range(2, p) if legendre(x, p) == -1)
    return n


def f2mul(u, v, p, n):
    return ((u[0] * v[0] + n * u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p)


def f2inv(u, p, n):
    norm = (u[0] * u[0] - n * u[1] * u[1]) % p
    ni = pow(norm, p - 2, p)
    return (u[0] * ni % p, (-u[1]) * ni % p)


def moebius_f2(m, z, p, n):
    # z = (x, y) with y != 0, never infinity and never rational under GL_2(F_p)
    a, b, c, d = m
    num = ((a * z[0] + b) % p, a * z[1] % p)
    den = ((c * z[0] + d) % p, c * z[1] % p)
    return f2mul(num, f2inv(den, p, n), p, n)


def action_sets(p):
    pts0 = p1_points(p)
    sp = [(pts0[i], pts0[j]) for i in range(len(pts0)) for j in range(i + 1, len(pts0))]
    n = fp2(p)
    ns = [(x, y) for x in range(p) for y in range(1, (p - 1) // 2 + 1)]  # pair {x+y r, x-y r}
    return pts0, sp, ns, n


def key0(z):
    return -1 if z is None else z


def perm(m, p):
    pts0, sp, ns, n = action_sets(p)
    i0 = {key0(z): k for k, z in enumerate(pts0)}
    img0 = [i0[key0(moebius_p1(m, z, p))] for z in pts0]
    isp = {frozenset((key0(a), key0(b))): k for k, (a, b) in enumerate(sp)}
    imgsp = [isp[frozenset((key0(moebius_p1(m, a, p)), key0(moebius_p1(m, b, p))))] for a, b in sp]
    ins = {}
    for k, (x, y) in enumerate(ns):
        ins[(x, y)] = k
        ins[(x, (-y) % p)] = k
    imgns = [ins[moebius_f2(m, (x, y), p, n)] for x, y in ns]
    return img0, imgsp, imgns


def fixed(img):
    return sum(1 for i, j in enumerate(img) if i == j)


def orbits(img):
    seen, c = [False] * len(img), 0
    for i in range(len(img)):
        if not seen[i]:
            c += 1
            j = i
            while not seen[j]:
                seen[j] = True
                j = img[j]
    return c


def main():
    rows = []
    for p in PRIMES:
        S, ST, T = (0, p - 1, 1, 0), (0, p - 1, 1, 1), (1, 1, 0, 1)
        pS, pST, pT = perm(S, p), perm(ST, p), perm(T, p)
        ref = formula(p)
        for k, name in enumerate(["X0", "Xsp+", "Xns+"]):
            d = len(pS[k])
            e2, e3, einf = fixed(pS[k]), fixed(pST[k]), orbits(pT[k])
            twelve_g = 12 + d - 3 * e2 - 4 * e3 - 6 * einf
            assert twelve_g % 12 == 0
            g = twelve_g // 12
            rows.append({"l": p, "curve": name, "d": d, "e2": e2, "e3": e3, "einf": einf,
                         "genus": g, "formula": ref[k], "agree": g == ref[k]})
    out = {"rows": rows, "all_agree": all(r["agree"] for r in rows)}
    print(json.dumps(out, sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()
