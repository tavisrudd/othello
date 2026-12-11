"""Finite-field verification of the general boundary phase lift through q^4 at p=11, 17."""
from __future__ import annotations

import argparse
from functools import lru_cache
from itertools import combinations, permutations
import json
from pathlib import Path
from typing import Any

from theta import C, points

E = list(combinations(range(5), 2))
N = 4


def inverse(M: list[list[int]], p: int) -> list[list[int]] | None:
    n = len(M)
    A = [[v % p for v in row] + [int(i == j) for j in range(n)] for i, row in enumerate(M)]
    for i in range(n):
        k = next((j for j in range(i, n) if A[j][i]), None)
        if k is None:
            return None
        A[i], A[k] = A[k], A[i]
        a = pow(A[i][i], -1, p)
        A[i] = [a * x % p for x in A[i]]
        for j in range(n):
            if i != j:
                factor = A[j][i]
                A[j] = [(v - factor * w) % p for v, w in zip(A[j], A[i])]
    return [r[n:] for r in A]


def initial_weights() -> list[int]:
    V = [-C(i, j) for i, j in E]
    for pi in permutations(range(5)):
        W = [-C(pi[i], pi[j]) for i, j in E]
        if sum(a == b for a, b in zip(V, W)) == 6:
            initial = [a + 2 * b for a, b in zip(V, W)]
            assert all(sum(v for v, e in zip(initial, E) if i in e) == 0 for i in range(5))
            assert len(set(abs(x) for x in initial)) > 1
            return initial
    raise AssertionError("no non-pentagon initial weights found")


def build_shells() -> list[list[tuple[int, ...]]]:
    shells: list[list[tuple[int, ...]]] = [[] for _ in range(N + 1)]
    for w in points(6, 0, 8 * N + 6):
        shells[(sum(x * x for x in w) - 6) // 8].append(w)
    return shells


def lift_prime(p: int, initial: list[int], shells: list[list[tuple[int, ...]]]) -> dict[str, Any]:
    Z = (0,) * (N + 1)
    ONE = (1,) + (0,) * N

    def add(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
        return tuple((x + y) % p for x, y in zip(a, b))

    def scale(a: tuple[int, ...], c: int) -> tuple[int, ...]:
        return tuple(x * c % p for x in a)

    def mul(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
        return tuple(sum(a[j] * b[i - j] for j in range(i + 1)) % p for i in range(N + 1))

    @lru_cache(None)
    def power(a: tuple[int, ...], k: int) -> tuple[int, ...]:
        if k == 0:
            return ONE
        if k < 0:
            v = [pow(a[0], -1, p)]
            for i in range(1, N + 1):
                v.append(-v[0] * sum(a[j] * v[i - j] for j in range(1, i + 1)) % p)
            return power(tuple(v), -k)
        if k == 1:
            return a
        t = power(a, k // 2)
        return mul(mul(t, t), a) if k % 2 else mul(t, t)

    def prod(args) -> tuple[int, ...]:
        t = ONE
        for a in args:
            t = mul(t, a)
        return t

    def cube_root(a: tuple[int, ...]) -> tuple[int, ...]:
        r = [next(x for x in range(1, p) if x**3 % p == a[0])] + [0] * N
        for i in range(1, N + 1):
            r[i] = (a[i] - power(tuple(r), 3)[i]) * pow(3 * r[0] ** 2, -1, p) % p
        assert power(tuple(r), 3) == a
        return tuple(r)

    def gradient(A: list[tuple[int, ...]]) -> tuple[list[tuple[int, ...]], list[tuple[int, ...]]]:
        R = cube_root(scale(prod(A), -1))
        rho = [mul(prod(A[k] for k, e in enumerate(E) if i in e), power(R, -1)) for i in range(5)]
        phases = [mul(a, power(mul(rho[i], rho[j]), -1)) for a, (i, j) in zip(A, E)]
        assert mul(prod(phases), R) == scale(ONE, -1)
        assert all(
            mul(power(rho[i], 2), prod(phases[k] for k, e in enumerate(E) if i in e)) == ONE
            for i in range(5)
        )
        g = [Z] * 6
        for k, shell in enumerate(shells):
            for w in shell:
                n = [(z - 1) // 2 for z in w[:5]]
                u = prod(
                    [power(a, n[i] * n[j]) for a, (i, j) in zip(phases, E)]
                    + [power(a, -v) for a, v in zip(rho, n)]
                )
                u = (0,) * k + u[: N + 1 - k]
                g = [add(v, scale(u, x)) for v, x in zip(g, w)]
        return g, phases

    chosen_cols: tuple[int, ...] | None = None
    K: list[list[int]] | None = None
    for cols in combinations(range(10), 5):
        J = [[2 - 4 * int(i in E[k]) for k in cols] for i in range(5)]
        inv_J = inverse(J, p)
        if inv_J is not None:
            chosen_cols = cols
            K = inv_J
            break
    assert chosen_cols is not None and K is not None

    A = [(x % p,) + (0,) * N for x in initial]
    for k in range(1, N + 1):
        g, _ = gradient(A)
        assert all(not any(r[:k]) for r in g)
        delta = [-sum(a * b[k] for a, b in zip(row, g[:5])) % p for row in K]
        for c_idx, d in zip(chosen_cols, delta):
            A[c_idx] = A[c_idx][:k] + (d,) + A[c_idx][k + 1 :]
        power.cache_clear()
    g, phases = gradient(A)
    assert not any(any(r) for r in g)
    return {
        "adjusted_columns": list(chosen_cols),
        "initial": initial,
        "period_phases": [list(ph) for ph in phases],
        "prime": p,
        "weights": [list(w) for w in A],
    }


def compute() -> list[dict[str, Any]]:
    initial = initial_weights()
    shells = build_shells()
    return [lift_prime(p, initial, shells) for p in (11, 17)]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="Output JSON path")
    args = parser.parse_args()
    data = compute()
    text = json.dumps(data, sort_keys=True, indent=2) + "\n"
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
