"""Shared constructions for C1404 (Paley conference matrices of order p^2+1).

Field F_{p^2} = F_p[t]/(t^2 - nr), elements (a, b) = a + b t in lexicographic order;
coordinate 0 is the apex, coordinate 1 + index(x) is the field point x.
"""
from __future__ import annotations
import itertools
import numpy as np


def field(p: int, nr: int):
    els = [(a, b) for a in range(p) for b in range(p)]
    def mul(x, y):
        return ((x[0] * y[0] + nr * x[1] * y[1]) % p, (x[0] * y[1] + x[1] * y[0]) % p)
    sq = {mul(x, x) for x in els if x != (0, 0)}
    assert len(sq) == (p * p - 1) // 2, "nr must be a nonresidue mod p"
    return els, sq, mul


def paley(p: int, nr: int) -> np.ndarray:
    els, sq, _ = field(p, nr)
    q = p * p
    C = np.zeros((q + 1, q + 1), dtype=np.int64)
    C[0, 1:] = 1
    C[1:, 0] = 1
    for i, x in enumerate(els):
        for j, y in enumerate(els):
            if i != j:
                d = ((x[0] - y[0]) % p, (x[1] - y[1]) % p)
                C[i + 1, j + 1] = 1 if d in sq else -1
    assert (C == C.T).all() and (C @ C == q * np.eye(q + 1, dtype=np.int64)).all()
    return C


def binary_states_bruteforce(C: np.ndarray, ell: int) -> np.ndarray:
    """All s in {+-1}^n with s_0 = +1 and C s = ell s, by full enumeration of 2^(n-1)."""
    n = len(C)
    q = n - 1
    Cc = C[1:, 1:].astype(np.int32)
    bits = np.arange(q)
    lo_bits = min(q, 18)
    found = []
    for hi in range(1 << (q - lo_bits)):
        code = (np.int64(hi) << lo_bits) | np.arange(1 << lo_bits, dtype=np.int64)
        V = (1 - 2 * ((code[:, None] >> bits[None, :]) & 1)).astype(np.int8)
        m = V.sum(1, dtype=np.int32) == ell          # apex row
        if not m.any():
            continue
        W = V[m].astype(np.int32)
        ok = ((1 + W @ Cc) == ell * W).all(1)
        found.extend(W[ok].tolist())
    found.sort(reverse=True)
    F = np.array([[1] + w for w in found], dtype=np.int64)
    assert (F @ C == ell * F).all()
    return F


def apex_stabilizer(p: int, nr: int):
    """Permutations of the q field points x -> a*sigma(x) + b, a a nonzero square, sigma in {id, Frobenius}."""
    els, sq, mul = field(p, nr)
    idx = {x: i for i, x in enumerate(els)}
    perms = []
    for frob in (False, True):
        for a in sorted(sq):
            for b in els:
                perm = []
                for x in els:
                    y = (x[0], (-x[1]) % p) if frob else x
                    y = mul(a, y)
                    perm.append(idx[((y[0] + b[0]) % p, (y[1] + b[1]) % p)])
                perms.append(tuple(perm))
    return perms
