#!/usr/bin/env python3
"""Independent stdlib replay of the golden-block audit.

Run from the repository root:

    python3 papers/golden-operator/verification/golden-block-audit-replay.py

The main checker works symbolically over Q(sqrt5)[x].  This replay uses only
integer arithmetic: the golden identity is evaluated over prime fields in
which 5 is a square (both square roots), the twisted character uses the
basis action on e_i ^ e_j rather than the trace formula, and the chamber
quartics are expanded with Fractions.
"""

from __future__ import annotations

import itertools
from fractions import Fraction

BASE_C = (
    (0, 1, 1, 1, -1, -1),
    (1, 0, -1, -1, -1, -1),
    (1, -1, 0, 1, 1, -1),
    (1, -1, 1, 0, -1, 1),
    (-1, -1, 1, -1, 0, -1),
    (-1, -1, -1, 1, -1, 0),
)
TRIPLES = tuple(itertools.combinations(range(6), 3))
PRIMES = (11, 19, 29, 31, 41, 59, 61, 71)


def sign_of(p) -> int:
    seen, sign = set(), 1
    for start in range(len(p)):
        if start in seen:
            continue
        length, j = 0, start
        while j not in seen:
            seen.add(j)
            j = p[j]
            length += 1
        if length % 2 == 0:
            sign = -sign
    return sign


def conjugate(c, p, sg):
    out = [[0] * 6 for _ in range(6)]
    for i in range(6):
        for j in range(6):
            out[p[i]][p[j]] = sg * c[i][j]
    return out


def tri(c):
    return tuple(c[i][j] * c[j][k] * c[k][i] for i, j, k in TRIPLES)


def classes():
    reps = {}
    for p in itertools.permutations(range(6)):
        c = conjugate(BASE_C, p, sign_of(p))
        reps.setdefault(tri(c), c)
    assert len(reps) == 6
    return [reps[k] for k in sorted(reps)]


def pf_mod(m, idx, p):
    if not idx:
        return 1
    first, total = idx[0], 0
    for pos in range(1, len(idx)):
        j = idx[pos]
        if m[first][j] % p:
            rest = idx[1:pos] + idx[pos + 1 :]
            sgn = 1 if pos % 2 == 1 else -1
            total += sgn * m[first][j] * pf_mod(m, rest, p)
    return total % p


def det_mod(m, p):
    m = [row[:] for row in m]
    n, d = len(m), 1
    for col in range(n):
        piv = next((r for r in range(col, n) if m[r][col] % p), None)
        if piv is None:
            return 0
        if piv != col:
            m[col], m[piv] = m[piv], m[col]
            d = -d
        d = d * m[col][col] % p
        inv = pow(m[col][col], -1, p)
        for r in range(col + 1, n):
            f = m[r][col] * inv % p
            for k in range(col, n):
                m[r][k] = (m[r][k] - f * m[col][k]) % p
    return d % p


def golden_identity(family) -> int:
    checks = 0
    for p in PRIMES:
        roots = [s for s in range(p) if s * s % p == 5 % p]
        assert len(roots) == 2
        inv2 = pow(2, -1, p)
        for s in roots:
            sinv = pow(s, -1, p)
            phi = (1 + s) * inv2 % p
            for c in family:
                pp = [[((i == j) + c[i][j] * sinv) * inv2 % p for j in range(6)] for i in range(6)]
                pm = [[((i == j) - c[i][j] * sinv) * inv2 % p for j in range(6)] for i in range(6)]
                cols = [[pp[i][j] for i in range(6)] for j in (0, 1, 2)]
                cols += [[pm[i][j] for i in range(6)] for j in (0, 1, 2)]
                vmat = [[cols[j][i] for j in range(6)] for i in range(6)]
                det_v = det_mod(vmat, p)
                gp = det_mod([[sum(a * b for a, b in zip(cols[i], cols[j])) % p for j in range(3)] for i in range(3)], p)
                gm = det_mod([[sum(a * b for a, b in zip(cols[i], cols[j])) % p for j in range(3, 6)] for i in range(3, 6)], p)
                assert gm in (phi**2 * gp % p, pow(phi, -2, p) * gp % p)
                assert det_v * det_v % p == gp * gm % p
                for k in range(40):
                    x = [(3 * k * k + 7 * i * k + i * i * i + 2 * i) % p for i in range(6)]
                    om = [[(x[i] - x[j]) * c[i][j] % p for j in range(6)] for i in range(6)]
                    pf = pf_mod(om, list(range(6)), p)
                    n = [[sum(cols[3 + i][r] * x[r] * cols[j][r] for r in range(6)) % p for j in range(3)] for i in range(3)]
                    # Pf = 4 Z and Z det V = 10 sqrt5 det N, so Pf det V = 40 s det N
                    assert pf * det_v % p == 40 * s * det_mod(n, p) % p
                    checks += 1
    return checks


def twisted_hom(family) -> Fraction:
    keyed = {tri(c): t for t, c in enumerate(family)}
    total = 0
    for g in itertools.permutations(range(6)):
        sg = sign_of(g)
        chi_a = sum(g[i] == i for i in range(6)) - 1
        chi = 0
        for c in family:
            moved = conjugate(c, g, sg)
            target = family[keyed[tri(moved)]]
            if target is not c:
                continue
            d = [1] + [target[0][j] * moved[0][j] for j in range(1, 6)]
            assert all(d[i] * d[j] * moved[i][j] == target[i][j] for i in range(6) for j in range(6))
            # M = D P_g sends e_i to d_{g i} e_{g i}
            for i, j in itertools.combinations(range(6), 2):
                gi, gj = g[i], g[j]
                if (gi, gj) == (i, j):
                    chi += sg * d[gi] * d[gj]
                elif (gi, gj) == (j, i):
                    chi -= sg * d[gi] * d[gj]
        total += chi_a * chi
    return Fraction(total, 720)


def poly_mul(a, b):
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def chamber_quartics():
    r = [Fraction(v) for v in (-3, -2, -1, 0, 1, 3)]
    pairs = [(r[0], r[5])] + [(r[k], r[k + 1]) for k in range(5)] + [(r[0], r[5])]
    quartics = []
    for a, b in pairs:
        weights = {pt: (2 if pt in (a, b) else -1) for pt in r}
        total = [Fraction(0)] * 6
        for pt, w in weights.items():
            prod = [Fraction(1)]
            for other in r:
                if other != pt:
                    prod = poly_mul(prod, [-other, Fraction(1)])
            total = [t + w * q for t, q in zip(total, prod)]
        assert total[5] == 0
        quartics.append(tuple(total[:5]))
    assert quartics[0] == quartics[-1]
    return len(set(quartics))


def main() -> int:
    family = classes()
    checks = golden_identity(family)
    hom = twisted_hom(family)
    assert hom == 1
    distinct = chamber_quartics()
    assert distinct == 6
    print(f"golden identity checks: {checks}")
    print(f"dim Hom_S6(A_X, twisted module) = {hom}")
    print(f"distinct pole-chamber quartics = {distinct}")
    print("golden-block audit replay: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
