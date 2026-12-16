from itertools import combinations, permutations

import numpy as np


def tensor(coeffs, p):
    """Symmetric T with C(x) = sum T_ijk x_i x_j x_k, entries mod p (p > 3)."""
    t = np.zeros((5, 5, 5), dtype=np.int64)
    for exponents, c in coeffs:
        idx = tuple(i for i in range(5) for _ in range(exponents[i]))
        perms = set(permutations(idx))
        share = c * pow(len(perms), -1, p) % p
        for q in perms:
            t[q] = (t[q] + share) % p
    return t
