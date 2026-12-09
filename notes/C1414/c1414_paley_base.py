"""C1414 shared constructions (rewrite of the packet's code/paley_base.py).

Paley conference matrices of order q+1 for q = p^2 (and q = p), the exact
meet-in-the-middle census of +-1 eigenvectors, and an exact modular rank.

Conventions.  F_{p^2} = F_p[t]/(t^2 - d) with d the least quadratic nonresidue
mod p; field elements (a, b) = a + b t in lexicographic order; coordinate 0 is
the apex (the point at infinity), coordinate 1 + index(x) is the field point x.
C[0][j] = C[j][0] = 1 (j > 0), C[0][0] = 0, C[x][y] = chi(x - y).  C is
symmetric because -1 is a square in F_{p^2}.  The eigenvalue used is s = p,
eigenspace E = ker(C - s I) of dimension (q+1)/2.

Only the packet's census, construction and rank routines are kept; its cut,
social-defect and Jacobian-spectrum experiments are outside C1414 and dropped.
"""
from __future__ import annotations

import itertools as it

import numpy as np

RANK_PRIME = (1 << 61) - 1  # Mersenne prime; modular rank <= rank over Q


def least_nonresidue(p: int) -> int:
    return next(a for a in range(2, p) if pow(a, (p - 1) // 2, p) == p - 1)


def paley_square(p: int):
    """Return (C, classes, field) for q = p^2.

    classes: for each square direction (a, b) (chi(a, b) = 1) the array
    lab[x] = a*y - b*x mod p, labelling the p parallel lines of that direction.
    """
    d = least_nonresidue(p)
    F = list(it.product(range(p), repeat=2))

    def mul(x, y):
        return ((x[0] * y[0] + d * x[1] * y[1]) % p, (x[0] * y[1] + x[1] * y[0]) % p)

    squares = {mul(x, x) for x in F if x != (0, 0)}
    assert len(squares) == (p * p - 1) // 2

    def chi(x):
        return 0 if x == (0, 0) else (1 if x in squares else -1)

    n = p * p + 1
    C = np.ones((n, n), dtype=np.int64)
    C[0, 0] = 0
    C[1:, 1:] = [[chi(((x[0] - y[0]) % p, (x[1] - y[1]) % p)) for y in F] for x in F]
    assert np.array_equal(C, C.T)
    assert np.array_equal(C @ C, (n - 1) * np.eye(n, dtype=np.int64))
    directions = [(1, a) for a in range(p)] + [(0, 1)]
    classes = [np.array([(a * y - b * x) % p for x, y in F]) for a, b in directions if chi((a, b)) == 1]
    assert len(classes) == (p + 1) // 2
    return C, classes, {"p": p, "nonresidue": d, "points": F, "mul": mul, "chi": chi}


def binary_census(C: np.ndarray, s: int) -> np.ndarray:
    """All x in {+-1}^n with x_0 = +1 and C x = s x, by exact meet in the middle.

    Split the free coordinates 1..n-1 into a left half (m) and right half.
    A x = 0 with A = C - sI is L(u) = -R(v) - A[:,0]; both sides are integer
    vectors of absolute value < 128 (checked), so int8 byte keys are exact.
    """
    n = len(C)
    A = C - s * np.eye(n, dtype=np.int64)
    m = (n - 1) // 2

    def bits(k):
        return np.array(list(it.product((-1, 1), repeat=k)), dtype=np.int64)

    U, V = bits(m), bits(n - 1 - m)
    L = U @ A[:, 1:1 + m].T
    R = V @ A[:, 1 + m:].T
    assert np.abs(L).max() < 128 and np.abs(R + A[:, 0]).max() < 128
    table: dict[bytes, list[int]] = {}
    for i, row in enumerate(L):
        table.setdefault(row.astype(np.int8).tobytes(), []).append(i)
    X = []
    for j, row in enumerate(-R - A[:, 0]):
        for i in table.get(row.astype(np.int8).tobytes(), []):
            X.append(np.r_[1, U[i], V[j]])
    X = np.array(sorted(map(tuple, X)), dtype=np.int64)
    assert np.array_equal(X @ C, s * X)
    return X


def rank_mod(rows, prime: int = RANK_PRIME) -> int:
    """Rank over F_prime of an integer matrix (a lower bound for the rank over Q)."""
    A = [[int(v) % prime for v in row] for row in rows]
    if not A:
        return 0
    r = 0
    for j in range(len(A[0])):
        k = next((i for i in range(r, len(A)) if A[i][j]), None)
        if k is None:
            continue
        A[r], A[k] = A[k], A[r]
        u = pow(A[r][j], -1, prime)
        piv = [v * u % prime for v in A[r][j:]]
        for i in range(r + 1, len(A)):
            c = A[i][j]
            if c:
                A[i][j:] = [(a - c * b) % prime for a, b in zip(A[i][j:], piv)]
        r += 1
        if r == len(A):
            break
    return r
