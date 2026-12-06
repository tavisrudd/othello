#!/usr/bin/env python3
"""Construct the degree-six Jacobian Macaulay matrix over F_11."""
import itertools
import json
import sys
from pathlib import Path

P = 11
ROOT = Path(__file__).resolve().parent


def monomials(degree, n=5):
    if n == 1:
        yield (degree,)
    else:
        for k in range(degree + 1):
            for tail in monomials(degree - k, n - 1):
                yield (k,) + tail


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def multiply(a, b):
    out = {}
    for x, u in a.items():
        for y, v in b.items():
            z = add(x, y)
            out[z] = (out.get(z, 0) + u*v) % P
    return {x: v for x, v in out.items() if v}


def matrices():
    # Points of P1(F5) use 5 for infinity. PSL2 orbit of {infinity,0,1}.
    def act(a, b, c, d, x):
        if x == 5:
            return 5 if c == 0 else a * pow(c, -1, 5) % 5
        denominator = (c*x + d) % 5
        return 5 if denominator == 0 else (a*x+b)*pow(denominator, -1, 5) % 5
    triples = sorted({tuple(sorted(act(a,b,c,d,x) for x in (5,0,1)))
                      for a,b,c,d in itertools.product(range(5), repeat=4)
                      if (a*d-b*c) % 5 == 1})
    assert len(triples) == 10
    # Variables are indexed by (infinity,0,1,2,3), and x_4 is minus their sum.
    units = [tuple(int(i == j) for i in range(5)) for j in range(5)]
    coord = {p: {units[i]: 1} for i, p in enumerate((5,0,1,2,3))}
    coord[4] = {e: P-1 for e in units}
    one = {(0,0,0,0,0): 1}
    cube = {}
    for q in (5,0,1,2,3,4):
        f = multiply(multiply(coord[q], coord[q]), coord[q])
        for e, a in f.items():
            cube[e] = (cube.get(e, 0) + a) % P
    for triple in triples:
        f = one
        for q in triple:
            f = multiply(f, coord[q])
        for e, a in f.items():
            cube[e] = (cube.get(e, 0) - 6*a) % P
    quadrics = []
    for i in range(5):
        q = {}
        for e, a in cube.items():
            if e[i]:
                ee = list(e)
                ee[i] -= 1
                ee = tuple(ee)
                q[ee] = (q.get(ee, 0) + e[i]*a) % P
        quadrics.append(q)
    columns = list(monomials(6))
    idx = {e:i for i,e in enumerate(columns)}
    rows = []
    for q in quadrics:
        for mon in monomials(4):
            row = [0] * len(columns)
            for e, a in q.items():
                row[idx[add(e, mon)]] = a
            rows.append(row)
    assert len(rows) == 350 and len(columns) == 210
    return rows, quadrics


def witness(rows):
    basis = {}
    selected = []
    for index, source in enumerate(rows):
        row = source[:]
        for col in sorted(basis):
            if row[col]:
                f = row[col]
                row = [(a-f*b) % P for a,b in zip(row, basis[col])]
        pivot = next((i for i,x in enumerate(row) if x), None)
        if pivot is not None:
            inv = pow(row[pivot], -1, P)
            basis[pivot] = [(v*inv) % P for v in row]
            selected.append((index, pivot))
    return selected


if __name__ == '__main__':
    rows, _ = matrices()
    if sys.argv[1:] == ['matrix']:
        print(' '.join(str(x) for row in rows for x in row))
    elif sys.argv[1:] == ['generate']:
        pairs = witness(rows)
        print(json.dumps({'field': 11, 'degree': 6, 'rows': 350,
                          'columns': 210, 'rank_lower_bound': len(pairs),
                          'row_indices': [x for x,_ in pairs],
                          'column_indices': [y for _,y in pairs]},
                         sort_keys=True, separators=(',', ':')))
    else:
        raise SystemExit('use matrix or generate')
