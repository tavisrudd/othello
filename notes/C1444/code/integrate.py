"""Constructive local-to-global integrator for binary deformation codes (adapted for C1444)."""
from __future__ import annotations

import json
from random import Random


def lines(r: int) -> list[tuple[int, int, int]]:
    return [(x, y, x ^ y) for x in range(1, 1 << r) for y in range(x + 1, 1 << r) if y < x ^ y]


def quotient(v: int, L: tuple[int, int, int]) -> int:
    return min(v, *(v ^ x for x in L))


def word(r: int, h: list[int], carry: int = 0) -> dict[tuple[int, int, int], int]:
    return {
        L: quotient(h[L[0]] ^ h[L[1]] ^ h[L[2]] ^ (L[0] & L[1] if carry else 0), L)
        for L in lines(r)
    }


def integrate_zero(r: int, d: dict[tuple[int, int, int], int]) -> list[int]:
    if r <= 2:
        if any(d.values()):
            raise ValueError("nonzero defect in dimension <= 2")
        return [0] * (1 << r)
    e = 1 << (r - 1)
    small = lines(r - 1)
    h0 = integrate_zero(r - 1, {L: quotient(d[L] & (e - 1), L) for L in small})
    f = {L: d[L] >> (r - 1) for L in small}
    g = [0] * e
    for x in range(1, e):
        b = x & -x
        if x != b:
            g[x] = g[x ^ b] ^ f[tuple(sorted((b, x ^ b, x)))]
    if any(g[x] ^ g[y] ^ g[z] != f[x, y, z] for x, y, z in small):
        raise ValueError("scalar consistency failure")
    h = [x ^ (e * a) for x, a in zip(h0, g)] + [0] * e
    for u in range(1, e):
        h[e ^ u] = (d[u, e, e ^ u] ^ h[u]) & (e - 1)

    def residual(u: int, v: int) -> tuple[int, int]:
        L = tuple(sorted((u ^ v, e ^ u, e ^ v)))
        x, y, z = L
        return quotient(d[L] ^ h[x] ^ h[y] ^ h[z], L), quotient(e, L)

    alpha = [0] * e
    for u in range(2, e):
        v, b = residual(1, u)
        if v not in (0, b):
            raise ValueError("exterior consistency failure")
        alpha[u] = int(v == b)
    for u in range(1, e):
        h[e ^ u] ^= u * alpha[u]
    if word(r, h) != d:
        raise ValueError("remaining triangle consistency failure")
    return h


def normalize(r: int, h: list[int]) -> list[int]:
    e = 1 << r
    h = list(h)
    basis = [h[1 << j] for j in range(r)]
    for x in range(1, e):
        for j, t in enumerate(basis):
            if x >> j & 1:
                h[x] ^= t
    diagonal = h[e - 1]
    for x in range(1, e):
        h[x] ^= x & diagonal
        if h[x] & (x & -x):
            h[x] ^= x
    return h


def parity(d: dict[tuple[int, int, int], int]) -> int:
    s = 0
    for x, y, z in lines(3):
        a = next(a for a in range(1, 8) if not ((a & x).bit_count() % 2 or (a & y).bit_count() % 2))
        s ^= (d[x, y, z] & a).bit_count() & 1
    return s


def recover(r: int, d: dict[tuple[int, int, int], int]) -> tuple[int, list[int]]:
    c = parity(d)
    k = word(r, [0] * (1 << r), c)
    h = normalize(r, integrate_zero(r, {L: v ^ k[L] for L, v in d.items()}))
    assert word(r, h, c) == d
    return c, h


def compute() -> dict:
    rng = Random(20261210)
    ranks = []
    for r in range(3, 7):
        exact = rejected = 0
        for i in range(100):
            h = normalize(r, [0] + [rng.randrange(1 << r) for _ in range(1, (1 << r))])
            c = i & 1
            d = word(r, h, c)
            assert recover(r, d) == (c, h)
            exact += 1
            L = next(iter(d))
            d[L] ^= quotient(4, L)
            try:
                cc, _ = recover(r, d)
                if cc != c:
                    raise ValueError("wrong arithmetic parity")
            except ValueError:
                rejected += 1
            else:
                raise AssertionError("single-block corruption accepted")
        ranks.append({
            "rank": r,
            "exact_reconstructions": exact,
            "single_block_rejections": rejected,
        })
    return {
        "schema": "c1444-integrate-v1",
        "seed": 20261210,
        "ranks": ranks,
    }


if __name__ == "__main__":
    print(json.dumps(compute(), sort_keys=True, indent=2))
