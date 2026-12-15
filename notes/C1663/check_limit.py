#!/usr/bin/env python3
"""Sanity checks for Theorem 5 of enumeration.org. Standard library only.

1. For lattice words, the hook sum of f(h) = ln(1 + exp(-alpha h)) against the bound used.
2. The resulting explicit upper bound on ln T_k(R,R) against exact counts.
3. Hook lengths against direct counting of path vertices above a cell.
"""
import random
import sys
from itertools import combinations
from math import exp, log, log1p, pi, sqrt
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_enumeration import table  # noqa: E402

f = lambda z: log1p(exp(-z))


def hook_sum(w, al):
    return sum(f(al * (j - i)) for i, j in combinations(range(len(w)), 2) if w[i] and not w[j])


def bound(R, al):
    n = 2 * R
    tail = sum(d * f(al * d) for d in range(1, n))
    return (n * sum(f(al * d) for d in range(1, n)) / 4 + tail / 2 + n * log(2) / 8)


rng, slack = random.Random(5), 1.0
for _ in range(3000):
    R, al = rng.randint(1, 24), rng.choice((.05, .1, .2, .4, .8, 1.6))
    mode = rng.randrange(3)
    if mode == 0:
        w = [1] * R + [0] * R
        rng.shuffle(w)
    else:
        b = rng.randint(1, R)
        w = []
        while len(w) < 2 * R:
            w += [mode - 1] * b + [2 - mode] * b
        w = w[:2 * R]
        while sum(w) != R:
            i = rng.randrange(2 * R)
            if (w[i] == 1) == (sum(w) > R):
                w[i] ^= 1
    h, b = hook_sum(w, al), bound(R, al)
    assert h <= b + 1e-9, (R, al, w)
    slack = min(slack, 1 - h / b)
print("hook inequality holds on 3000 words, least relative slack", round(slack, 3))

# Step i = 1 moves down (a row), step 0 moves right reversed roles are symmetric.
for _ in range(200):
    R = rng.randint(1, 7)
    w = [1] * R + [0] * R
    rng.shuffle(w)
    X, Y, V = 0, R, [(0, R)]
    for a in w:
        X, Y = (X + 1, Y) if a else (X, Y - 1)
        V.append((X, Y))
    direct = sorted(sum(x < p and y < q for p, q in V) for x in range(R) for y in range(R)
                    if any(x < p and y < q for p, q in V))
    assert direct == sorted(j - i for i, j in combinations(range(2 * R), 2) if w[i] and not w[j])
print("hook lengths equal the number of path vertices above a cell")

for k, size in ((0, 12), (1, 12), (2, 12), (3, 12), (5, 8)):
    T = table(k, size)
    al = pi / sqrt(48 * (k + 1))
    for R in range(1, size + 1):
        assert log(T[R][R]) <= 2 * R * log(2) + bound(R, al) + al * (k + 1) * (2 * R - 1)
    print("k", k, "ln T/R", round(log(T[size][size]) / size, 3), "leading term",
          round(pi * sqrt((k + 1) / 3), 3))
