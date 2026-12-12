"""Exact checks of the finite-game / projective-pattern reductions (adapted for C1444)."""
from __future__ import annotations

from collections import Counter
from itertools import combinations, product
from random import Random
import json


def add(x: tuple[int, ...], y: tuple[int, ...], m: int) -> tuple[int, ...]:
    return tuple((a + b) % m for a, b in zip(x, y))


def neg(x: tuple[int, ...], m: int) -> tuple[int, ...]:
    return tuple(-a % m for a in x)


def mul(a: int, x: tuple[int, ...], m: int) -> tuple[int, ...]:
    return tuple(a * b % m for b in x)


def optimal_carry(p: int, r: int):
    X = list(product(range(p), repeat=r))
    N = len(X)
    R = p * p
    idx = {x: i for i, x in enumerate(X)}
    z = [[idx[neg(add(x, y, p), p)] for y in X] for x in X]
    # Constant kernel translations normalize the first two players at zero.
    F = [
        [(0,) * r] + [add(x, mul(p, h, R), R) for x, h in zip(X[1:], hs)]
        for hs in product(X, repeat=N - 1)
    ]
    best = -1
    witness = None
    for a in F:
        for b in F:
            counts = [Counter() for _ in X]
            for i, x in enumerate(a):
                for j, y in enumerate(b):
                    counts[z[i][j]][neg(add(x, y, R), R)] += 1
            score = sum(max(c.values()) for c in counts)
            if score > best:
                best = score
                # Deterministic tie-breaking on sorted keys for canonical witness
                c_strat = [
                    min(c.items(), key=lambda kv: (-kv[1], kv[0]))[0]
                    for c in counts
                ]
                witness = (a, b, c_strat)
    assert witness is not None
    return best, tuple(dict(zip(X, f)) for f in witness)


def det3(a: tuple[int, ...], b: tuple[int, ...], c: tuple[int, ...], inds: tuple[int, int, int]) -> int:
    i, j, k = inds
    return (
        a[i] * (b[j] * c[k] - b[k] * c[j])
        - a[j] * (b[i] * c[k] - b[k] * c[i])
        + a[k] * (b[i] * c[j] - b[j] * c[i])
    )


def is_line(a: tuple[int, ...], b: tuple[int, ...], c: tuple[int, ...], m: int) -> bool:
    return all(det3(a, b, c, I) % m == 0 for I in combinations(range(len(a)), 3))


def tag_check(p: int, r: int, strats) -> tuple[int, int]:
    X = list(strats[0])
    R = p * p
    zero = (0,) * (r + 2)
    tags = ((1, 0), (0, 1), (-1 % p, -1 % p))
    tl = ((1, 0), (0, 1), (-1 % R, -1 % R))
    lifts = {(t + x): u + f[x] for t, u, f in zip(tags, tl, strats) for x in X}
    assert len(lifts) == 3 * len(X)
    norms = {mul(pow(next(a for a in v if a), -1, p), v, p) for v in lifts}
    assert len(norms) == len(lifts) and zero not in lifts
    wins = preserved = 0
    seen = set()
    for x, y in product(X, repeat=2):
        z = neg(add(x, y, p), p)
        vs = (tags[0] + x, tags[1] + y, tags[2] + z)
        a, b, c = (lifts[v] for v in vs)
        win = not any(add(add(a, b, R), c, R))
        pres = is_line(a, b, c, R)
        assert win == pres
        wins += win
        preserved += pres
        seen.add(vs)
    assert len(seen) == len(X) ** 2
    return wins, preserved


def sym_lift(r: int, x: int) -> tuple[int, ...]:
    s = [i for i in range(r) if x >> i & 1]
    w = len(s)
    if w == 2:
        return tuple(1 if i == s[0] else 3 if i == s[1] else 0 for i in range(r))
    return tuple(1 if i in s else 2 if w >= 3 else 0 for i in range(r))


def sign_count(lifts: list[tuple[int, ...]], r: int) -> tuple[int, int, int]:
    N = 1 << r
    P = 0
    for x in range(1, N):
        for y in range(x + 1, N):
            z = x ^ y
            if y >= z:
                continue
            a, b, c = (lifts[i] for i in (x, y, z))
            pres = is_line(a, b, c, 4)
            sign_wins = sum(
                not any(add(add(mul(s, a, 4), mul(t, b, 4), 4), mul(u, c, 4), 4))
                for s, t, u in product((1, 3), repeat=3)
            )
            assert sign_wins == 2 * pres
            P += pres
    counts = []
    for s, t, u in product((1, 3), repeat=3):
        count = sum(
            not any(add(add(mul(s, lifts[x], 4), mul(t, lifts[y], 4), 4), mul(u, lifts[x ^ y], 4), 4))
            for x, y in product(range(N), repeat=2)
        )
        counts.append(count)
    assert sum(counts) == 12 * P + 12 * (N - 1) + 8
    return P, max(counts), sum(counts)


def compute() -> dict:
    exact_carry = []
    for p, r in ((2, 1), (2, 2), (3, 1)):
        best, strats = optimal_carry(p, r)
        N = p ** r
        wins, preserved = tag_check(p, r, strats)
        assert wins == best and preserved == best
        exact_carry.append({
            "p": p,
            "r": r,
            "best_wins": best,
            "total_tuples": N * N,
            "tag_wins": wins,
            "tag_preserved": preserved,
            "strategies": [[list(f[x]) for x in sorted(f)] for f in strats],
        })

    rng = Random(20261210)
    binary_sign_controls = []
    for r in range(3, 7):
        N = 1 << r
        for _ in range(10):
            lifts = [(0,) * r] + [
                tuple(((x >> i) & 1) + 2 * rng.randrange(2) for i in range(r))
                for x in range(1, N)
            ]
            sign_count(lifts, r)
        P, M, S = sign_count([sym_lift(r, x) for x in range(N)], r)
        binary_sign_controls.append({
            "rank": r,
            "symmetric_preserved_lines": P,
            "best_sign_ghz_wins": M,
            "total_tuples": N * N,
            "sum_over_8_signs": S,
            "random_controls_passed": 10,
            "seed": 20261210,
        })

    return {
        "schema": "c1444-verify-v1",
        "exact_carry_optima": exact_carry,
        "binary_sign_controls": binary_sign_controls,
    }


if __name__ == "__main__":
    print(json.dumps(compute(), sort_keys=True, indent=2))
