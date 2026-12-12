"""Digit-by-digit exact recovery of framed projective lifts modulo 2^n (adapted for C1444)."""
from __future__ import annotations

import json
from random import Random

from decode import Geometry, canon
from integrate import normalize, recover


def complement(L: tuple[int, int, int], r: int) -> tuple[int, ...]:
    span = {0, *L}
    out = []
    for i in range(r):
        e = 1 << i
        if e not in span:
            out.append(i)
            span |= {x ^ e for x in span}
    assert len(span) == 1 << r and len(out) == r - 2
    return tuple(out)


def solve_mod(columns, b, m: int) -> tuple[int, ...]:
    r = len(b)
    A = [[c[i] % m for c in columns] + [b[i] % m] for i in range(r)]
    for j in range(r):
        i = next(i for i in range(j, r) if A[i][j] & 1)
        A[i], A[j] = A[j], A[i]
        u = pow(A[j][j], -1, m)
        A[j] = [v * u % m for v in A[j]]
        for i in range(r):
            if i == j:
                continue
            u = A[i][j]
            A[i] = [(a - u * c) % m for a, c in zip(A[i], A[j])]
    return tuple(row[-1] for row in A)


def residues(G: Geometry, cols, m: int):
    eye = [tuple(int(i == j) for i in range(G.r)) for j in range(G.r)]
    return {
        L: solve_mod([cols[L[0]], cols[L[1]], *(eye[i] for i in complement(L, G.r))], cols[L[2]], m)[2:]
        for L in G.lines
    }


def standard(G: Geometry):
    return [tuple((x >> i) & 1 for i in range(G.r)) for x in range(G.N)]


def extend(cols, h, k: int):
    return [tuple(a + ((h[x] >> i) & 1) * (1 << k) for i, a in enumerate(col)) for x, col in enumerate(cols)]


def decode_tower(G: Geometry, w, n: int):
    cols = standard(G)
    for k in range(1, n):
        m = 1 << k
        baseline = residues(G, cols, 2 * m)
        digit = {}
        for L, v in w.items():
            if v is None or any((a - b) % m for a, b in zip(v, baseline[L])):
                digit[L] = None
                continue
            bits = sum((((a - b) // m) & 1) << i for i, a, b in zip(complement(L, G.r), v, baseline[L]))
            digit[L] = canon(bits, L)
        d = G.decode(digit, 0)
        c, h = recover(G.r, d)
        assert c == 0
        cols = extend(cols, h, k)
    return cols


def compute() -> dict:
    rng = Random(20261210)
    cases = []
    total_reconstructions = 0
    for r, n, trials in ((3, 5, 8), (4, 4, 6), (5, 3, 2)):
        G = Geometry(r)
        dmin = (1 << (r - 1)) - 2
        M = 1 << n
        for trial in range(trials):
            cols = standard(G)
            for k in range(1, n):
                h = normalize(r, [0] + [rng.randrange(G.N) for _ in range(1, G.N)])
                cols = extend(cols, h, k)
            raw = residues(G, cols, M)
            w = raw.copy()
            e = trial % (dmin // 2)
            s = dmin - 1 - 2 * e
            bad = rng.sample(list(G.lines), e + s)
            for L in bad[:e]:
                v = list(w[L])
                i = rng.randrange(r - 2)
                v[i] = (v[i] + rng.randrange(1, M)) % M
                w[L] = tuple(v)
            for L in bad[e:]:
                w[L] = None
            assert decode_tower(G, w, n) == cols
            x = 3
            v = 4
            h = [0] * G.N
            h[x] = v
            assert x != G.N - 1
            changed = [
                tuple((a + b) % M for a, b in zip(col2, col1))
                for col2, col1 in zip(cols, extend([tuple(0 for _ in range(r))] * G.N, h, n - 1))
            ]
            assert sum(raw[L] != z for L, z in residues(G, changed, M).items()) == dmin
        total_reconstructions += trials
        cases.append({
            "rank": r,
            "precision_exp": n,
            "modulus": M,
            "d_min": dmin,
            "full_reconstructions_passed": trials,
            "distance_witnesses_passed": trials,
        })
    return {
        "schema": "c1444-tower-v1",
        "seed": 20261210,
        "total_full_reconstructions": total_reconstructions,
        "cases": cases,
    }


if __name__ == "__main__":
    print(json.dumps(compute(), sort_keys=True, indent=2))
