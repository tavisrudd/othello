#!/usr/bin/env python3
"""Characteristic-three homogeneous Jacobian Macaulay matrices."""
import itertools
import subprocess
import sys

# Terms are coefficient followed by variable indices, repeated with multiplicity.
P = [(1,(0,0,0)), (1,(0,0,1)), (-2,(0,1,1)), (-1,(1,1,1)),
     (-1,(1,2,2)), (1,(0,3,3)), (1,(1,3,3)), (2,(2,3,4)), (-1,(0,4,4))]
Q = [(-1,(0,0,1)), (-1,(0,1,1)), (1,(0,2,2)), (1,(1,3,3)),
     (-1,(0,4,4)), (-1,(1,4,4))]
B = [(1,(0,0,1)), (-1,(0,2,2)), (1,(0,3,3)), (-1,(1,2,2)),
     (-1,(1,3,3)), (-1,(1,4,4)), (1,(2,3,4)), (-1,(1,1,1))]

def terms(items):
    out = {}
    for c, inds in items:
        e = tuple(inds.count(i) for i in range(5))
        out[e] = (out.get(e, 0) + c) % 3
    return {e:c for e,c in out.items() if c}

def monomials(degree):
    return [tuple(xs.count(i) for i in range(5)) for xs in itertools.combinations_with_replacement(range(5), degree)]

def matrix(f):
    polys = [f]
    for i in range(5):
        d = {}
        for e,c in f.items():
            if e[i]:
                key = tuple(x - (j == i) for j,x in enumerate(e))
                d[key] = c * e[i] % 3
        polys.append(d)
    cols = monomials(6)
    index = {e:i for i,e in enumerate(cols)}
    rows = []
    for poly in polys:
        degree = 3 if poly is f else 4
        for m in monomials(degree):
            row = [0]*len(cols)
            for e,c in poly.items():
                row[index[tuple(a+b for a,b in zip(e,m))]] = c
            rows.append(row)
    assert len(rows) == 385 and len(cols) == 210
    return rows

def python_rank(rows):
    basis = {}
    for row in rows:
        row = row[:]
        for pivot in sorted(basis):
            value = row[pivot]
            if value:
                row = [(a-value*b)%3 for a,b in zip(row,basis[pivot])]
        try:
            pivot = next(i for i,v in enumerate(row) if v)
        except StopIteration:
            continue
        factor = row[pivot]
        basis[pivot] = [(factor*v)%3 for v in row]
    return len(basis)

def main():
    fs = {'A+':terms(P), 'A-':terms(P+[(2*c,i) for c,i in Q]),
          'B+':terms(B+[(1,(0,0,0))]), 'B-':terms(B+[(-1,(0,0,0))]),
          **{f'C{i}':terms([(1,(i,i,i))]) for i in range(4)}}
    for name,f in fs.items():
        rows = matrix(f)
        if len(sys.argv) == 3 and sys.argv[1] == '--native':
            data = ' '.join(str(rows[r][c]) for c in range(210) for r in range(385))
            result = int(subprocess.check_output([sys.argv[2]], input=data, text=True))
        else:
            result = python_rank(rows)
        print(name, result, '/ 210')

if __name__ == '__main__':
    main()
