"""Johnson edge-residue codes E_p on K_{p+2}, Schur squares, CSS parameters, and self-dual completions."""
from __future__ import annotations

import argparse
from collections import Counter
from itertools import combinations, product
import json
from math import comb, factorial
from pathlib import Path
from typing import Any

import numpy as np

from modular import inv, null, rank, rref, same, schur


def compositions(n: int, k: int):
    if k == 1:
        yield (n,)
        return
    for a in range(n + 1):
        for r in compositions(n - a, k - 1):
            yield (a,) + r


def histogram_weights(v: int, p: int) -> dict[int, int]:
    N = comb(v, 2)
    W: Counter[int] = Counter()
    for c in compositions(v, p):
        if sum(i * a for i, a in enumerate(c)) % p:
            continue
        z = comb(c[0], 2) + sum(c[i] * c[-i] for i in range(1, (p + 1) // 2))
        m = factorial(v)
        for a in c:
            m //= factorial(a)
        W[N - z] += m
    assert sum(W.values()) == p ** (v - 1)
    return dict(sorted(W.items()))


def complement(A, B, p: int):
    R = rref(A, p)[0]
    out = []
    for b in B:
        T = rref(np.vstack((R, b)), p)[0]
        if len(T) > len(R):
            out.append(b)
            R = T
    return np.array(out, dtype=np.int64)


def diagonalize(H, p: int):
    H = np.array(H, copy=True) % p
    n = len(H)
    T = np.eye(n, dtype=np.int64)
    for i in range(n):
        if H[i, i] == 0:
            j = next((j for j in range(i + 1, n) if H[j, j]), None)
            if j is not None:
                H[[i, j]] = H[[j, i]]
                H[:, [i, j]] = H[:, [j, i]]
                T[[i, j]] = T[[j, i]]
            else:
                j, k = next((j, k) for j in range(i, n) for k in range(j + 1, n) if H[j, k])
                if j != i:
                    H[[i, j]] = H[[j, i]]
                    H[:, [i, j]] = H[:, [j, i]]
                    T[[i, j]] = T[[j, i]]
                H[i] += H[k]
                H[:, i] += H[:, k]
                T[i] += T[k]
                H %= p
                T %= p
        assert H[i, i]
        for j in range(i + 1, n):
            c = int(H[j, i]) * pow(int(H[i, i]), -1, p) % p
            H[j] = (H[j] - c * H[i]) % p
            H[:, j] = (H[:, j] - c * H[:, i]) % p
            T[j] = (T[j] - c * T[i]) % p
    assert np.array_equal(H, np.diag(np.diag(H)))
    return T, np.diag(H)


def factor_form(H, p: int):
    T, d = diagonalize(H, p)
    n = len(d)
    E = np.zeros((n, n), dtype=np.int64)
    squares = {i * i % p: i for i in range(1, p)}
    nu = next(i for i in range(1, p) if i not in squares)
    ns: list[int] = []
    for i, a in enumerate(d):
        if int(a) in squares:
            E[i, i] = squares[int(a)]
        else:
            ns.append(i)
    assert len(ns) % 2 == 0
    a, b = next((a, b) for a in range(p) for b in range(p) if (a * a + b * b) % p == nu)
    for i, j in zip(ns[::2], ns[1::2]):
        u = squares[int(d[i]) * pow(nu, -1, p) % p]
        v = squares[int(d[j]) * pow(nu, -1, p) % p]
        E[i, i] = u * a
        E[i, j] = u * b
        E[j, i] = -v * b
        E[j, j] = v * a
    E = inv(T, p) @ E % p
    assert np.array_equal(E @ E.T % p, H % p)
    return E


def compute() -> dict[str, Any]:
    results: dict[str, Any] = {}
    for p in (3, 5, 7, 11, 13):
        v = p + 2
        edges = list(combinations(range(v), 2))
        N = len(edges)
        M = np.array([[int(i in e) for e in edges] for i in range(v)], dtype=np.int64)
        X = (M[:-1] - M[-1]) % p
        assert rank(X, p) == v - 1 and not np.any(X @ X.T % p) and not np.any(X.sum(axis=1) % p)
        B = (v * M.T @ M - 4) % p
        assert same(X, B, p) and not np.any(B @ B % p)
        Q = schur(X, p)
        assert len(Q) == N - 1 and not np.any(Q.sum(axis=1) % p)
        D = null(X, p)
        assert len(D) == N - v + 1
        assert not np.any((M @ D.T - (M @ D.T)[0]) % p)
        assert np.array_equal(null(Q, p), np.ones((1, N), dtype=np.int64))
        if p <= 7:
            assert all(rank(X[:, list(t)], p) == 3 for t in combinations(range(N), 3))
        w = np.zeros(N, dtype=np.int64)
        for e, a in zip(((0, 1), (1, 2), (2, 3), (0, 3)), (1, -1, 1, -1)):
            w[edges.index(e)] = a
        assert not np.any(X @ w % p)
        W = histogram_weights(v, p) if p <= 7 else None
        if W is not None:
            assert min(k for k in W if k) == 2 * p
        if p <= 5:
            check: Counter[int] = Counter()
            for u in product(range(p), repeat=v - 1):
                u_full = u + ((-sum(u)) % p,)
                check[sum((u_full[i] + u_full[j]) % p != 0 for i, j in edges)] += 1
            assert W == dict(sorted(check.items()))
        U = complement(X, D, p)
        m = len(U)
        assert m == N - 2 * (v - 1)
        E = factor_form(-U @ U.T % p, p)
        G = np.block([[X, np.zeros((len(X), m), dtype=np.int64)], [U, E]])
        assert len(G) * 2 == G.shape[1] and rank(G, p) == len(G) and not np.any(G @ G.T % p)
        if p == 3:
            weights = Counter(
                int(np.count_nonzero(np.array(u, dtype=np.int64) @ G % p))
                for u in product(range(p), repeat=len(G))
            )
            assert weights == {0: 1, 6: 264, 9: 440, 12: 24}
        results[str(p)] = {
            "N": N,
            "completion": G.tolist(),
            "completion_length": N + m,
            "css_k": m,
            "d": 2 * p,
            "dual_d": 4,
            "generator": X.tolist(),
            "k": v - 1,
            "trade_rank": N - 1,
            "weight_enumerator": None if W is None else {str(k): int(val) for k, val in W.items()},
        }
    return results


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
