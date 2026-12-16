from itertools import combinations, product
from pathlib import Path
import runpy

import numpy as np
from sage.all import EllipticCurve, GF, PolynomialRing, QQ, matrix, vector

INCIDENCE = runpy.run_path(str(Path(__file__).with_name('fano-shadow.py')))
GROUP = INCIDENCE['marked_permutations']()
PRIME = 97
IDENTITY = tuple(range(6))


def inverse(g):
    return tuple(g.index(i) for i in IDENTITY)


def compose(g, h):
    return tuple(g[i] for i in h)


def conjugate(h, g):
    return compose(compose(h, g), inverse(h))


def class_representatives():
    classes = {tuple(sorted(GROUP.index(conjugate(h, g)) for h in GROUP)) for g in GROUP}
    return [GROUP[indices[0]] for indices in sorted(classes)]


def chart_points(fixed, free):
    rows = np.tile(np.array(fixed, dtype='int64'), (PRIME**len(free), 1))
    if free:
        rows[:, free] = np.indices([PRIME]*len(free)).reshape((len(free), -1)).T
    return rows


def cubic_zeros(rows, coeff):
    gradient = np.zeros_like(rows)
    values = np.zeros(len(rows), dtype='int64')
    for exponents, c in coeff:
        i,j,k = [i for i in range(5) for _ in range(exponents[i])]
        values += c*rows[:,i]*rows[:,j]*rows[:,k]
        for a,b,d in ((i,j,k),(j,k,i),(k,i,j)):
            gradient[:,a] += c*rows[:,b]*rows[:,d]
    mask = values % PRIME == 0
    return rows[mask], gradient[mask] % PRIME


def frobenius_matrix(basis):
    minor = basis.matrix_from_columns(basis.pivots())
    return (minor.apply_map(lambda x:x**PRIME)*minor.inverse()).change_ring(GF(PRIME))
