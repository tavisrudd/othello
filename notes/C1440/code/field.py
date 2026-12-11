"""Explicit finite-field arithmetic tables for F_{p^f}."""
from __future__ import annotations

from itertools import product
import numpy as np


class Field:
    def __init__(self, p: int, f: int, poly: list[int] | None = None):
        self.p = p
        self.f = f
        self.q = q = p**f
        self.poly = poly
        D = np.array([[(a // p**i) % p for i in range(f)] for a in range(q)], dtype=np.int64)
        weights = p ** np.arange(f, dtype=np.int64)
        self.add = ((D[:, None, :] + D[None, :, :]) % p) @ weights
        self.sub = ((D[:, None, :] - D[None, :, :]) % p) @ weights
        self.mul = np.zeros((q, q), dtype=np.int64)
        if f == 1:
            self.mul = np.outer(np.arange(q), np.arange(q)) % p
        else:
            assert poly is not None
            powers = [np.eye(f, dtype=np.int64)[i] for i in range(f)]
            for k in range(f, 2 * f - 1):
                powers.append(
                    sum((-poly[i] * powers[k - f + i] for i in range(f)), np.zeros(f, dtype=np.int64)) % p
                )
            M = np.zeros((q, q, f), dtype=np.int64)
            for i, j in product(range(f), repeat=2):
                M += np.outer(D[:, i], D[:, j])[:, :, None] * powers[i + j]
            self.mul = (M % p) @ weights
        assert all(np.count_nonzero(self.mul[i] == 1) == 1 for i in range(1, q))

    def pow(self, a, k: int):
        a = np.asarray(a)
        r = np.ones_like(a, dtype=np.int64)
        while k:
            if k & 1:
                r = self.mul[r, a]
            a = self.mul[a, a]
            k //= 2
        return r

    def mm(self, A, B):
        r = np.zeros((len(A), B.shape[1]), dtype=np.int64)
        for j in range(A.shape[1]):
            r = self.add[r, self.mul[A[:, j, None], B[j, None, :]]]
        return r
