"""Rational multi-prime flag lifting (CRT) and local p-adic equal-diagonal Hensel lifting."""
from __future__ import annotations

import argparse
from itertools import combinations, product
import json
from math import gcd
from pathlib import Path
from typing import Any

import numpy as np
from sympy import Matrix, ZZ, eye, ones
from sympy.matrices.normalforms import smith_normal_form
from sympy.ntheory.modular import crt

from modular import inv, rank, rref, same, solve


def val(x: int, p: int) -> int:
    x = abs(int(x))
    assert x
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def center(Y, p: int):
    Y = np.array(Y, dtype=np.int64, copy=True)
    assert not np.any(Y.sum(axis=1) % p)
    Y[:, -1] -= Y.sum(axis=1)
    return Y


def flag_lift(X, p: int, exps: list[int]):
    X = center(X, p)
    r, n = X.shape
    a = max(exps)
    assert rank(X, p) == r and not np.any(X @ X.T % p)
    Y = np.vstack((X, np.ones(n, dtype=np.int64))) % p
    Z = np.array([solve(Y, np.eye(r + 1, dtype=np.int64)[i], p) for i in range(r)], dtype=np.int64).T
    assert np.array_equal(X @ Z % p, np.eye(r, dtype=np.int64)) and not np.any(Z.sum(axis=0) % p)
    target = np.diag([p**j for j in exps])
    steps: list[int] = []
    for j in range(1, a + 1):
        D = target - X @ X.T
        assert not np.any(D % p**j)
        Y_corr = center((D // p**j % p) @ Z.T * pow(2, -1, p) % p, p)
        X += p**j * Y_corr
        assert not np.any((target - X @ X.T) % p ** (j + 1)) and not np.any(X.sum(axis=1))
        steps.append(j + 1)
    return X, steps


def matrix_mod(A: Matrix, p: int, h: int):
    mod = p**h
    out = []
    for i in range(A.rows):
        row = []
        for x in A.row(i):
            a, b = map(int, x.as_numer_denom())
            assert gcd(b, p) == 1
            row.append(a * pow(b, -1, mod) % mod)
        out.append(row)
    return np.array(out, dtype=np.int64)


def layers(A: Matrix, p: int, a: int):
    M = matrix_mod(p**a * A, p, a + 1)
    mod = p ** (a + 1)
    out = []
    k = 0
    while k < M.shape[1] and np.any(M[:, k:]):
        v = min(val(int(x), p) for x in M[:, k:].flat if x)
        i, j = np.argwhere(M[:, k:] % p ** (v + 1) != 0)[0]
        j += k
        M[:, [k, j]] = M[:, [j, k]]
        d = p**v
        out.append((v, M[:, k] // d % p))
        u = pow(int(M[i, k] // d), -1, mod // d)
        c = M[i, k + 1 :] // d * u % (mod // d)
        M[:, k + 1 :] = (M[:, k + 1 :] - M[:, k, None] * c) % mod
        k += 1
    assert rank([x for _, x in out], p) == len(out)
    return {j: rref([x for v, x in out if v <= a - j], p)[0] for j in range(1, a + 1)}


def compute_flag_lift() -> dict[str, Any]:
    N = 19
    r = 3
    inputs = {
        3: ([1, -1, 1, -1, 1, -1], [1, 2, 3]),
        5: ([1, -1, 2, -2], [1, 1, 2]),
        7: ([1, -1, 2, -2, 3, -3], [2, 3, 3]),
    }
    local: dict[int, np.ndarray] = {}
    original: dict[int, np.ndarray] = {}
    cert: dict[str, Any] = {}
    for p, (u, exps) in inputs.items():
        X = np.zeros((r, N), dtype=np.int64)
        for i in range(r):
            X[i, i * len(u) : (i + 1) * len(u)] = u
        X = np.array([[1, 1, 0], [0, 1, 1], [1, 0, 0]], dtype=np.int64) @ X
        original[p] = X % p
        Y, steps = flag_lift(X, p, exps)
        local[p] = Y
        cert[str(p)] = {
            "exponents": exps,
            "input": original[p].tolist(),
            "local_lift": Y.tolist(),
            "precision_steps": steps,
        }

    mods = [p ** (max(exps) + 1) for p, (_, exps) in inputs.items()]
    mod = int(np.prod(mods))
    A = Matrix(r, N, lambda i, j: int(crt(mods, [int(local[p][i, j]) for p in inputs])[0]))
    for i in range(r):
        s = sum(A.row(i))
        assert s % mod == 0
        A[i, N - 1] -= s
    H = A * A.T
    P = A.T * H.inv() * A
    J = ones(N) / N
    R = eye(N) - J - P
    assert P * P == P and R * R == R and P * R == Matrix.zeros(N) and P * ones(N, 1) == Matrix.zeros(N, 1)
    S = smith_normal_form(H, domain=ZZ)

    for p, (_, exps) in inputs.items():
        a = max(exps)
        L = layers(P, p, a)
        M = layers(R, p, a)
        assert sorted(val(int(S[i, i]), p) for i in range(r)) == sorted(exps)
        for j in range(1, a + 1):
            expected = original[p][[i for i, x in enumerate(exps) if x >= j]]
            assert same(L[j], expected, p) and same(M[j], expected, p)
        vals: list[int] = []
        for T in combinations(range(N), r):
            d = P.extract(T, T).det()
            if d:
                num, den = d.as_numer_denom()
                vals.append(val(int(num), p) - val(int(den), p))
        assert min(vals) == -sum(exps)
        cert[str(p)]["frame_determinant_coefficient_valuation"] = min(vals)
        cert[str(p)]["layers"] = {str(j): x.tolist() for j, x in L.items()}

    cert["rational_lift"] = {
        "basis": [[int(x) for x in A.row(i)] for i in range(r)],
        "gram": [[int(x) for x in H.row(i)] for i in range(r)],
        "smith_diagonal": [int(S[i, i]) for i in range(r)],
    }
    return cert


def connected(A) -> bool:
    todo = [0]
    seen = {0}
    for i in todo:
        for j in np.flatnonzero(A[i]):
            j_int = int(j)
            if j_int not in seen:
                seen.add(j_int)
                todo.append(j_int)
    return len(seen) == len(A)


def quadric_lift(p: int, h: int = 6) -> dict[str, Any]:
    cols = [v for v in product(range(p), repeat=4) if any(v) and (v[0] * v[3] - v[1] * v[2]) % p == 0]
    X = np.array(cols, dtype=np.int64).T
    r, N = X.shape
    S = np.array([[0, 0, 0, 1], [0, 0, -1, 0], [0, -1, 0, 0], [1, 0, 0, 0]], dtype=np.int64)
    assert N == (p - 1) * (p + 1) ** 2 and N % p and rank(X, p) == r
    B = X.T @ S @ X % p
    assert not np.any(np.diag(B)) and not np.any(X @ X.T % p) and not np.any(X.sum(axis=1) % p)
    assert connected(B != 0) and connected((B == 0) & (~np.eye(N, dtype=bool)))
    upper = [(i, j) for i in range(r) for j in range(i, r)]

    def F(Y, mod: int):
        H = Y @ Y.T - p * S
        d = np.sum(Y * (S @ Y), axis=0) - p * r * pow(N, -1, mod)
        return np.array([H[i, j] for i, j in upper] + list(Y.sum(axis=1)) + list(d[:-1]), dtype=np.int64) % mod

    J = np.zeros((len(upper) + r + N - 1, r * N), dtype=np.int64)
    for a, (i, j) in enumerate(upper):
        J[a, i * N : (i + 1) * N] += X[j]
        J[a, j * N : (j + 1) * N] += X[i]
    for i in range(r):
        J[len(upper) + i, i * N : (i + 1) * N] = 1
    SX = S @ X
    for j in range(N - 1):
        J[len(upper) + r + j, np.arange(r) * N + j] = 2 * SX[:, j]
    _, P = rref(J, p)
    assert len(P) == len(J)
    Jinv = inv(J[:, P], p)

    for j in range(1, h):
        mod = p ** (j + 1)
        f = F(X, mod)
        assert not np.any(f % p**j)
        delta = np.zeros(r * N, dtype=np.int64)
        delta[P] = Jinv @ (-f // p**j) % p
        X = (X + p**j * delta.reshape(r, N)) % mod
        assert not np.any(F(X, mod))

    mod = p**h
    A = X.T @ S @ X % mod
    assert np.array_equal(A % p, B) and not np.any((A @ A - p * A) % mod)
    assert not np.any(A.sum(axis=1) % mod) and np.all(np.diag(A) == p * r * pow(N, -1, mod) % mod)
    assert not np.any((X @ X.T - p * S) % mod) and not np.any(X.sum(axis=1) % mod)
    return {
        "N": N,
        "form": S.tolist(),
        "jacobian_rank": len(P),
        "lift_basis": X.tolist(),
        "p": p,
        "precision": h,
    }


def compute_local_tight_lifts() -> list[dict[str, Any]]:
    return [quadric_lift(p) for p in (3, 5, 7)]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-flag", type=Path, help="Output JSON path for flag_lift")
    parser.add_argument("--out-local", type=Path, help="Output JSON path for local_tight_lifts")
    args = parser.parse_args()
    flag_data = compute_flag_lift()
    local_data = compute_local_tight_lifts()
    if args.out_flag:
        args.out_flag.parent.mkdir(parents=True, exist_ok=True)
        args.out_flag.write_text(json.dumps(flag_data, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    if args.out_local:
        args.out_local.parent.mkdir(parents=True, exist_ok=True)
        args.out_local.write_text(json.dumps(local_data, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    if not args.out_flag and not args.out_local:
        print(json.dumps({"flag_lift": flag_data, "local_tight_lifts": local_data}, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
