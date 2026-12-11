"""Exact prime-field linear algebra routines (integer arrays modulo p)."""
from __future__ import annotations

import numpy as np


def rref(A, p: int):
    A = np.array(A, dtype=np.int64, copy=True) % p
    r = 0
    piv: list[int] = []
    for j in range(A.shape[1]):
        ix = np.flatnonzero(A[r:, j])
        if not len(ix):
            continue
        k = r + int(ix[0])
        A[[r, k]] = A[[k, r]]
        A[r] = A[r] * pow(int(A[r, j]), -1, p) % p
        b = A[:, j].copy()
        b[r] = 0
        A = (A - b[:, None] * A[r]) % p
        piv.append(j)
        r += 1
        if r == len(A):
            break
    return A[:r], piv


def rank(A, p: int) -> int:
    return len(rref(A, p)[1])


def null(A, p: int):
    A = np.asarray(A)
    R, P = rref(A, p)
    n = A.shape[1]
    F = [i for i in range(n) if i not in P]
    B = np.zeros((len(F), n), dtype=np.int64)
    for k, j in enumerate(F):
        B[k, j] = 1
        B[k, P] = -R[:, j] % p
    return B


def solve(A, b, p: int):
    A = np.asarray(A)
    b = np.asarray(b).reshape(-1, 1)
    R, P = rref(np.hstack((A, b)), p)
    assert A.shape[1] not in P, "inconsistent"
    x = np.zeros(A.shape[1], dtype=np.int64)
    x[P] = R[:, -1]
    assert np.array_equal(A @ x % p, b[:, 0] % p)
    return x


def inv(A, p: int):
    n = len(A)
    R, P = rref(np.hstack((A, np.eye(n, dtype=np.int64))), p)
    assert P == list(range(n))
    return R[:, n:]


def same(A, B, p: int) -> bool:
    return bool(np.array_equal(rref(A, p)[0], rref(B, p)[0]))


def schur(A, p: int):
    return rref([a * b % p for i, a in enumerate(A) for b in A[i:]], p)[0]
