"""Paley residue codes, Smith flags, prime-order Hankel specialization, and order-10 rectified simplex bridge."""
from __future__ import annotations

import argparse
from collections import Counter
from itertools import combinations, product
import json
from math import comb
from pathlib import Path
from typing import Any

import networkx as nx
import numpy as np
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

from field import Field
from modular import null, rank, rref, same, schur


def valuation(x: int, p: int, cap: int) -> int:
    if not x:
        return cap
    v = 0
    while v < cap and x % p == 0:
        x //= p
        v += 1
    return v


def column_layers(A, p: int, cap: int):
    modulus = p**cap
    A = np.array(A, dtype=np.int64, copy=True) % modulus
    _, cols = A.shape
    k = 0
    out = []
    while k < cols and np.any(A[:, k:]):
        v = min(valuation(int(a), p, cap) for a in A[:, k:].flat)
        i, j = np.argwhere(A[:, k:] % p ** (v + 1) != 0)[0]
        j += k
        A[:, [k, j]] = A[:, [j, k]]
        d = p**v
        u = pow(int(A[i, k] // d), -1, modulus // d)
        out.append((v, (A[:, k] // d) % p))
        c = A[i, k + 1 :] // d * u % (modulus // d)
        A[:, k + 1 :] = (A[:, k + 1 :] - A[:, k, None] * c) % modulus
        k += 1
    assert rank([x for _, x in out], p) == len(out)
    return out


def det_mod(A, p: int) -> int:
    A = np.array(A, dtype=np.int64, copy=True) % p
    n = len(A)
    d = 1
    for i in range(n):
        k = next((k for k in range(i, n) if A[k, i]), None)
        if k is None:
            return 0
        if k != i:
            A[[i, k]] = A[[k, i]]
            d = -d
        a = int(A[i, i])
        d = d * a % p
        A[i + 1 :] = (A[i + 1 :] - (A[i + 1 :, i] * pow(a, -1, p))[:, None] * A[i]) % p
    return d % p


def paley_matrix(F: Field):
    q = F.q
    m = (q - 1) // 2
    z = F.pow(F.sub, m)
    C = np.ones((q + 1, q + 1), dtype=np.int64)
    C[:q, :q] = np.where(z == F.p - 1, -1, z)
    C[q, q] = 0
    assert np.array_equal(C @ C, q * np.eye(q + 1, dtype=np.int64))
    return C


def proj(x, p: int) -> tuple[int, ...]:
    a = next(int(val) for val in x if val)
    return tuple(int(b) * pow(a, -1, p) % p for b in x)


def compute() -> dict[str, Any]:
    results: dict[str, Any] = {}
    matrices: dict[int, np.ndarray] = {}
    cases = (
        (5, 1, None),
        (3, 2, [1, 0]),
        (13, 1, None),
        (17, 1, None),
        (5, 2, [2, 0]),
        (7, 2, [1, 0]),
        (3, 4, [2, 1, 0, 0]),
        (5, 3, [1, 1, 0]),
    )
    for p, f, poly in cases:
        F = Field(p, f, poly)
        q = F.q
        m = (q - 1) // 2
        C = paley_matrix(F)
        matrices[q] = C
        exps = [j for j in range(m + 1) if all((j // p**i) % p <= (p - 1) // 2 for i in range(f))]
        V = np.array([list(F.pow(np.arange(q), j)) + [int(j == m)] for j in exps], dtype=np.int64)
        H = np.zeros((len(exps), len(exps)), dtype=np.int64)
        for i, j in enumerate(exps):
            H[i, exps.index(m - j)] = ((-1) ** j * comb(m, j)) % p
        assert np.array_equal(F.mm(F.mm(V.T, H), V), C % p)
        R = rref(C, p)[0]
        s = len(R)
        assert s == len(exps) == ((p + 1) // 2) ** f and not np.any(R @ R.T % p)
        Q = schur(R, p)
        assert len(Q) == q and np.array_equal(null(Q, p), np.ones((1, q + 1), dtype=np.int64))
        assert set(i + j for i in exps for j in exps) == set(range(q))
        assert np.count_nonzero(F.pow(np.arange(q), m) == 1) == m
        layers = column_layers(C, p, f + 1)
        hist = dict(sorted(Counter(v for v, _ in layers).items()))
        assert len(layers) == q + 1 and all(hist.get(i, 0) == hist.get(f - i, 0) for i in range(f + 1))
        if q <= 49:
            D = smith_normal_form(Matrix(C.tolist()), domain=ZZ)
            assert hist == dict(
                sorted(Counter(valuation(abs(int(D[i, i])), p, f + 1) for i in range(q + 1)).items())
            )
        if f % 2 == 0:
            a = f // 2
            lam = p**a
            plus = column_layers(lam * np.eye(q + 1, dtype=np.int64) + C, p, a + 1)
            minus = column_layers(lam * np.eye(q + 1, dtype=np.int64) - C, p, a + 1)
            for j in range(1, a + 1):
                layer_j = lambda x: [r for v, r in x if v <= a - j]
                assert same(layer_j(plus), layer_j(minus), p) and same(layer_j(plus), layer_j(layers), p)
        if f == 1:
            rng = np.random.default_rng(q)
            for _ in range(20):
                w = rng.integers(0, p, q + 1, dtype=np.int64)
                w[-1] = -int(w[:-1].sum()) % p
                K = V * w @ V.T % p
                moments = [sum(int(w[t]) * pow(t, j, p) for t in range(q)) % p for j in range(q)]
                moments[-1] = (moments[-1] + int(w[-1])) % p
                assert np.array_equal(K, np.array([[moments[i + j] for j in exps] for i in exps], dtype=np.int64))
                if q == 5:
                    c_val = (
                        sum(
                            int(C[i, j] * C[j, k] * C[k, i] * w[i] * w[j] * w[k])
                            for i, j, k in combinations(range(6), 3)
                        )
                        % 5
                    )
                    assert c_val == det_mod(K, p)
            if q <= 13:
                for T in combinations(range(q + 1), s):
                    assert det_mod(C[np.ix_(T, T)], p) == det_mod(H, p) * det_mod(V[:, T], p) ** 2 % p
        results[str(q)] = {
            "code_generator": R.tolist(),
            "f": f,
            "minimum_distance": (q + 3) // 2,
            "p": p,
            "rank": s,
            "smith_exponents": {str(k): int(v) for k, v in hist.items()},
            "square_rank": len(Q),
        }

    # Exhaustive characteristic-5 singular locus check in moment coordinates (3124 nonzero vectors).
    curves = {proj([pow(t, j, 5) for j in range(5)], 5) for t in range(5)}
    curves.add((0, 0, 0, 0, 1))
    sing: set[tuple[int, ...]] = set()
    for a, b, c, d, e in product(range(5), repeat=5):
        if not any((a, b, c, d, e)):
            continue
        grad = (
            c * e - d * d,
            -2 * (b * e - c * d),
            a * e + 2 * b * d - 3 * c * c,
            -2 * (a * d - b * c),
            a * c - b * b,
        )
        if all(x % 5 == 0 for x in grad):
            sing.add(proj((a, b, c, d, e), 5))
    assert sing == curves

    # Explicit order-10 rectified simplex <-> Paley(9) equivalence (canonical lexicographically-min perm).
    E = list(combinations(range(5), 2))
    M = np.array([[int(i in e) for e in E] for i in range(5)], dtype=np.int64)
    C0 = np.ones((10, 10), dtype=np.int64) - np.eye(10, dtype=np.int64) - 2 * ((M.T @ M) == 1)
    assert np.array_equal(C0 @ C0, 9 * np.eye(10, dtype=np.int64)) and np.all(C0.sum(axis=1) == -3)
    assert np.array_equal(2 * (5 * M.T @ M - 4) + 3, 15 * np.eye(10, dtype=np.int64) - 5 * C0)
    D_sw = np.r_[1, C0[0, 1:]]
    C1 = D_sw[:, None] * C0 * D_sw
    P = matrices[9]
    order = [9] + list(range(9))
    P = P[np.ix_(order, order)]
    G1 = nx.from_numpy_array((C1[1:, 1:] == 1).astype(int))
    G2 = nx.from_numpy_array((P[1:, 1:] == 1).astype(int))
    iso = nx.algorithms.isomorphism.GraphMatcher(G1, G2)
    perm = min([0] + [m[i] + 1 for i in range(9)] for m in iso.isomorphisms_iter())
    assert np.array_equal(C1, P[np.ix_(perm, perm)])
    assert same(C0, (5 * M.T @ M - 4) % 3, 3)

    for sgn in (-1, 1):
        states = [
            (1,) + a
            for a in product((-1, 1), repeat=9)
            if np.array_equal(C0 @ np.array((1,) + a, dtype=np.int64), sgn * 3 * np.array((1,) + a, dtype=np.int64))
        ]
        assert len(states) == 6
        if sgn == -1:
            expected = [np.ones(10, dtype=np.int64)] + [2 * M[i] - 1 for i in range(5)]
            assert set(states) == {tuple(int(v) for v in x * x[0]) for x in expected}

    results["9"]["rectified_simplex_permutation"] = perm
    results["9"]["rectified_simplex_switch"] = D_sw.tolist()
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
