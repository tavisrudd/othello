#!/usr/bin/env python3
"""Check a nonzero 204-by-204 minor and the six displayed solutions."""
import json
from pathlib import Path
from eleven_singular import matrices

P = 11
root = Path(__file__).resolve().parent
cert = json.loads((root / 'eleven_singular.json').read_text())
assert (cert['field'], cert['degree'], cert['rows'], cert['columns'],
        cert['rank_lower_bound']) == (11, 6, 350, 210, 204)
rows, quadrics = matrices()
ri, ci = cert['row_indices'], cert['column_indices']
assert len(set(ri)) == len(set(ci)) == 204
assert all(0 <= i < 350 for i in ri) and all(0 <= i < 210 for i in ci)
a = [[rows[i][j] for j in ci] for i in ri]
det = 1
for j in range(204):
    k = next(i for i in range(j, 204) if a[i][j] % P)
    if k != j:
        a[j], a[k] = a[k], a[j]
        det = -det
    pivot = a[j][j] % P
    det = det * pivot % P
    inv = pow(pivot, -1, P)
    for i in range(j+1, 204):
        factor = a[i][j] * inv % P
        if factor:
            for h in range(j+1, 204):
                a[i][h] = (a[i][h] - factor*a[j][h]) % P
            a[i][j] = 0
assert det % P
for i in range(6):
    x = [1]*6
    x[i] = -5
    for q in quadrics:
        assert sum(c * __import__('math').prod(x[j]**e[j] for j in range(5))
                   for e,c in q.items()) % P == 0
print(f'nonzero determinant {det % P}; six distinct projective zeros')
