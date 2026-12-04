#!/usr/bin/env python3
"""Replay one crossing using the paper's marked incidences and anchor table."""
from fractions import Fraction
from itertools import permutations
from math import gcd, prod
from pathlib import Path
import lzma
import re

HERE = Path(__file__).resolve().parent

def det(rows):
    n = len(rows)
    return sum((-1) ** sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
               * prod(rows[i][p[i]] for i in range(n)) for p in permutations(range(n)))

def square(vertices):
    o, x, opposite, y = vertices
    axes = [tuple((a - b + 3) % 6 - 3 for a, b in zip(end, o)) for end in (x, y)]
    assert tuple((o[i] + axes[0][i] + axes[1][i]) % 6 for i in range(5)) == opposite
    return o, *axes

components, pairs = {}, []
for line in (HERE / 'wall/marked-incidences.txt').read_text().splitlines():
    values = tuple(map(int, re.findall(r'\d+', line)))
    if line.startswith('component '):
        components[values[:2]] = values[2:]
    elif line.startswith('node-pair '):
        pairs.append(values)
assert len(pairs) == 45

def from_pair(index):
    _, _, p, q, d, e = pairs[index - 1]
    return square([components[p, 0], components[0, d], components[q, 0], components[0, e]])

assert pairs[30] == (13, 26, 2, 512, 10324, 5393)
assert components[2, 0] == (4, 2, 0, 0, 0)
left, right = from_pair(31), from_pair(26)
perm, signs = (4, 2, 0, 1, 3), 28

def transform(x):
    return tuple((-1 if signs >> i & 1 else 1) * x[j] for i, j in enumerate(perm))

b = tuple((x + y) % 6 for x, y in zip(left[0], transform(right[0])))
A = (*left[1:], *(transform(x) for x in right[1:]))
v = (1, 1, 1, 0, 0)
assert b == (0, 0, 2, 2, 2)
assert A == ((0, -2, 0, -2, -2), (-2, 0, -2, -2, 0),
             (2, 0, -2, 0, -2), (-2, 0, 2, 2, 0))
rows = tuple(zip(*A, tuple(-x for x in v)))
d = det(rows)
assert d == 96
rhs = tuple(-x for x in b)  # k = 0
solution = tuple(Fraction(det(tuple(tuple(rhs[i] if j == c else rows[i][j]
                                         for j in range(5)) for i in range(5))), d)
                 for c in range(5))
assert solution == (Fraction(1, 3), Fraction(5, 6), Fraction(2, 3), Fraction(1, 6), Fraction(-2, 3))
assert all(0 < x < 1 for x in solution[:4]) and abs(solution[4]) < 2
minors = tuple((-1) ** i * det(rows[:i] + rows[i + 1:]) for i in range(5))
index = gcd(*minors)
normal = tuple(x // index for x in minors)
assert (index, normal) == (32, (0, -2, -1, 1, 1))
assert index * abs(sum(x * y for x, y in zip(normal, v))) == abs(d)
weight = abs(d) * (2 - abs(solution[4]))
assert weight == 128
with lzma.open(HERE / 'data/full-anchors.txt.xz', 'rt') as f:
    row = next(line.split() for line in f if line.startswith('g WW 42013 28 '))
assert int(row[4]) == -1 and int(row[11 + 7 - 1]) == 116736
print('fixture square 31 begins at component [2, 0], offset 42000')
print('interior y=(1/3,5/6,2/3,1/6), t=-2/3; row WW 42013 28 support 7 = 116736')
print('one identity-sheet crossing: +128 in U_3, +1024 in the weighted sum')

# One mixed box after multiplication by three in both source circles.
mixed = next(i + 1 for i, pair in enumerate(pairs) if set(pair[:2]) == {7, 11})
o, s1, s2 = from_pair(mixed)
assert o == (0, 0, 4, 2, 0)
assert set((s1, s2)) == {(-2, -2, -2, 0, 0), (2, 2, 0, 2, 0)}
rows = tuple(zip((6, 0, 0, 0, 0), (0, 6, 0, 0, 0), s1, s2))
index = gcd(*(det(rows[:i] + rows[i+1:]) for i in range(5)))
halved = tuple(tuple(v // 2 for v in row) for row in rows)
wraps = gcd(*(det(halved[:i] + halved[i+1:]) for i in range(5)))
assert (index, wraps) == (144, 9)
assert -Fraction(index * wraps, 6) == -Fraction(index**2, 96) == -216
print('Mixed three-division example: index 144, 9 wraps, correction -216')
