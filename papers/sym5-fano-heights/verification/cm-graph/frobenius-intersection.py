"""Recover the signed, degree-one projected Fano shadow from twisted fixed lines."""
from itertools import combinations, permutations
import json

import numpy as np
from sage.all import (EllipticCurve, GF, block_diagonal_matrix, identity_matrix, matrix,
                      polygen, vector, zero_matrix)

from fixed_lines import (GROUP, IDENTITY, PRIME, class_representatives, compose,
                         conjugate, inverse)

FIELD = GF(11)
TRIPLES = list(combinations(range(5), 3))
DOUBLES = list(combinations(range(5), 2))
COORDINATES = [i+tuple(5+j for j in ab) for i in TRIPLES for ab in DOUBLES]
PAIRS = list(combinations(range(10), 2))


def sign(word):
    return (-1)**sum(a>b for a,b in combinations(word,2))


def second_minor(m, row, col):
    i,j = row
    a,b = col
    return m[i,a]*m[j,b]-m[i,b]*m[j,a]


def edge_action(g):
    a = inverse(g)
    return matrix(FIELD, 5,5, lambda i,j:int(a[j]==i)-int(a[5]==i))


def invariant_forms(actions):
    reynolds = zero_matrix(FIELD, 100)
    for g in actions:
        three = matrix(FIELD, 10,10,
                       [g.matrix_from_rows_and_columns(i,j).det() for i in TRIPLES for j in TRIPLES])
        two = matrix(FIELD, 10,10, [second_minor(g,i,j) for i in DOUBLES for j in DOUBLES])
        reynolds += three.tensor_product(two)
    reynolds /= FIELD(60)
    assert reynolds**2 == reynolds
    basis = matrix(FIELD, reynolds.row_space().basis())
    assert basis.nrows() == 3
    return basis


def inverse_pairing():
    gram = identity_matrix(FIELD,5)+matrix(FIELD,5,5,[1]*25)
    form = zero_matrix(FIELD,10)
    form.set_block(0,5,gram)
    form.set_block(5,0,-gram)
    # Unit-scale form. The actual fourfold trace is four times this form.
    pairing = matrix(FIELD,45,45,[form[a,b]*form[c,d]-form[a,c]*form[b,d]+form[a,d]*form[b,c]
                                  for a,b in PAIRS for c,d in PAIRS])
    return np.array(pairing.inverse(), dtype='int64')


def central_weights():
    c = {}
    for g in GROUP:
        chi = sum(g[i]==i for i in IDENTITY)-1
        c[g] = int(FIELD(int(g == IDENTITY))-(1+5*chi)/FIELD(60))
    weights = matrix(FIELD, [[c[compose(inverse(g),h)] for h in GROUP] for g in GROUP])
    assert weights**2 == weights and weights.rank() == 34
    return weights


def cup_indices():
    tables = []
    for w in range(5):
        rows = []
        for i,ab in enumerate(PAIRS):
            for j,cd in enumerate(PAIRS):
                word = (w,)+ab+cd
                key = tuple(sorted(word))
                if len(set(word)) == 5 and key in COORDINATES:
                    rows.append((i,j,COORDINATES.index(key),sign(word)))
        tables.append(np.array(rows))
    return tables


def projected_graph():
    # Literal alternating average on the mixed Künneth terms of both graphs.
    out = vector(FIELD,100)
    for g in permutations(range(5)):
        for a,b,c in [(g[0],g[1]+5,-1),(g[0]+5,g[1],PRIME)]:
            for d,e,h in [(g[2],g[3]+5,-1),(g[2]+5,g[3],PRIME)]:
                word = (a,b,d,e,g[4])
                out[COORDINATES.index(tuple(sorted(word)))] += sign(g)*sign(word)*c*h
    return out / FIELD(120)
