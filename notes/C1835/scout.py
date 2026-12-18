"""Bitset search primitives for recovering the selected q=23 witness."""

from random import Random

rng = Random(1835)
Q = 23
points = range(Q * Q)


def bits(m):
    while m:
        b = m & -m
        yield b.bit_length() - 1
        m -= b


def line(i, j):
    x, y = divmod(i, Q)
    a, b = divmod(j, Q)
    if x == a:
        return ((1 << Q) - 1) << (x * Q)
    d = (b - y) * pow(a - x, -1, Q) % Q
    return sum(1 << (k * Q + (y + (k - x) * d) % Q) for k in range(Q))


lines = [[line(i, j) if i != j else 0 for j in points] for i in points]
kill = [
    lines[i][i // Q * Q + (i + 1) % Q] | lines[i][(i + Q) % (Q * Q)] for i in points
]


def add(s, m, x):
    m &= ~kill[x]
    for p in s:
        m &= ~lines[p][x]
    return m


def menu(s):
    m = (1 << (Q * Q)) - 1
    for i, x in enumerate(s):
        assert m >> x & 1
        m = add(s[:i], m, x)
    return m


def defect(s, m, x):
    n = add(s, m, x)
    for y in bits(n):
        l = add(s + [x], n, y)
        if not l:
            return False
        if l.bit_count() == 2 and add(s + [x, y], l, next(bits(l))):
            return False
    return True


def guards(s, m):
    for x in bits(m):
        n = add(s, m, x)
        if not n:
            return False
        if any(add(s + [x], n, y) for y in bits(n)):
            return False
    return True


def sampled_root():
    # Replay only the prefix needed for the hit. The exploratory sample
    # used 30,000 draws. No statistical conclusion depends on it.
    for _ in range(25018):
        s = [0, 24, 58, 77, 98]
        while len(s) < 8:
            s.append(rng.choice(list(bits(menu(s)))))
    return s
