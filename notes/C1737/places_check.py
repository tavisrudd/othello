"""Replay at all residue roots using division polynomials, plus smooth 11."""

import json
from functools import cache
from flint import fq_default_ctx, fq_default_poly_ctx, fmpz_mod_poly_ctx
from saturate import Mat, P, good_poly

phi = P([1] * 29, 4)
z = P([0, 1], 4)


def red(x):
    return P([int(t) % 2 for t in x], 2)


def inv(x):
    g, u, _ = red(x).xgcd(red(phi))
    assert g == 1
    u = P([int(t) for t in u], 4)
    return u * (2 - x * u) % phi


def psi(x):
    @cache
    def p(j):
        if j < 3:
            return x**0 if j else x * 0
        if j == 3:
            return (3 * x**4 + 3 * x) % phi
        if j == 4:
            return (2 * x**6 + 2 * x**3 - 1) % phi
        m = j // 2
        if j % 2:
            return (p(m + 2) * p(m) ** 3 - p(m - 1) * p(m + 1) ** 3) % phi
        return p(m) * (p(m + 2) * p(m - 1) ** 2 - p(m - 2) * p(m + 1) ** 2) % phi

    return p


def verify(x, certificate):
    y = psi(x)(29)
    x = (x - y * inv(good_der(x))) % phi
    p = psi(x)
    assert p(29) == 0

    @cache
    def X(j):
        return (x - p(j - 1) * p(j + 1) * inv(p(j) ** 2)) % phi

    m, f = {}, {}
    for j in range(1, 29):
        u = inv(X(j) - X(2 * j % 29))
        m[j] = p(2 * j) * inv(p(j) ** 4) * (u - 3 * X(j) ** 2) % phi
        f[j] = X(j) * u % phi
    odd, even = [], []
    for i in range(14):
        b = c = 0 * z
        for d in range(1, 29):
            j = pow(2, 11 * i, 29) * pow(d, -5, 29) % 29
            b += z**d * m[j]
            c += (z**d - 1) * f[j]
        odd.append(b % phi)
        even.append(c % phi)

    def matrix(rows):
        return Mat([[int(t[j]) % 2 for j in range(28)] for t in rows], 2)

    def check(rows, masks):
        assert matrix(rows).rank() == 14 - len(masks)
        assert not masks or Mat(
            [[(v >> j) & 1 for j in range(14)] for v in masks], 2
        ).rank() == len(masks)
        halves = []
        for v in masks:
            t = sum((r for j, r in enumerate(rows) if v >> j & 1), 0 * z)
            assert red(t) == 0 and v.bit_count() % 2 == 0
            halves.append(P([int(a) // 2 for a in t], 4))
        return halves

    check(even, certificate[0])
    check(odd, certificate[1])
    full = odd[:11] + check_global(odd)
    extra = check(full, certificate[2])
    assert all(v < 2048 for v in certificate[2])
    assert matrix(full + extra).rank() == 14
    p.cache_clear()


def check_global(odd):
    for v in (3741, 5031, 10062):
        assert red(sum((r for j, r in enumerate(odd) if v >> j & 1), 0 * z)) == 0
    return [
        P(
            [
                int(a) // 2
                for a in sum((r for j, r in enumerate(odd) if v >> j & 1), 0 * z)
            ],
            4,
        )
        for v in (3741, 5031, 10062)
    ]


der = good_poly().derivative()


def good_der(x):
    y = x * 0
    for t in reversed(list(der)):
        y = (y * x + int(t)) % phi
    return y


def smooth():
    k = fq_default_ctx(modulus=fmpz_mod_poly_ctx(11)([1] * 29))
    w = k.gen()
    A = []
    for a in (1, 2):
        D, H = [], []
        for i in range(14):
            b = c = k.zero()
            for d in range(1, 29):
                t = w ** (a * pow(2, 11 * i, 29) * pow(d, -5, 29) % 29)

                def point(u):
                    x = 4 * u / (1 - u) ** 2
                    return x, x * (1 + u) / (1 - u)

                x, y = point(t)
                X, Y = point(t * t)
                b += w**d * (y - Y) / (x - X)
                c += (w**d - 1) * x / (x - X)
            D.append([int(b.polynomial()[j]) for j in range(28)])
            H.append([int(c.polynomial()[j]) for j in range(28)])
        assert [Mat(rows, 11).rank() for rows in (D, H, D + H)] == [7, 7, 14]
        A.append(D + H)
    assert Mat([s + t for s, t in zip(*A)], 11).rank() == 28


if __name__ == "__main__":
    smooth()
    k = fq_default_ctx(modulus=fmpz_mod_poly_ctx(2)([1] * 29))
    r = fq_default_poly_ctx(k)
    cert = json.load(open("places.json"))
    assert len(cert) == 15
    n = 0
    for g, e in good_poly().factor()[1]:
        masks = cert[str(sum(int(t) << i for i, t in enumerate(g)))]
        roots = r([int(t) for t in g]).roots()
        assert len(roots) == 28
        for x, _ in roots:
            verify(P([int(t) for t in x.polynomial()], 4), masks)
            n += bool(masks[2])
    assert n == 84
    print("420 dyadic roots, 84 exceptional, smooth pair rank 28")
