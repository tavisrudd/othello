"""A_5 = PSL_2(F_5) acting on the six labels 0..5 = points (inf,0,1,4,2,3) of P^1(F_5).

A permutation is a tuple perm with perm[i] = image of label i ("one-line form").
The action on vectors is (g v)_q = v_{g^{-1} q}, i.e. g e_q = e_{g(q)}.
"""
from itertools import combinations

INF = "inf"
LABEL_POINTS = (INF, 0, 1, 4, 2, 3)
POINT_LABEL = {pt: i for i, pt in enumerate(LABEL_POINTS)}


def _mobius(a, b, c, d, q):
    if q == INF:
        return INF if c == 0 else (a * pow(c, -1, 5)) % 5
    num, den = (a * q + b) % 5, (c * q + d) % 5
    return INF if den == 0 else (num * pow(den, -1, 5)) % 5


def _build():
    perms = set()
    for a in range(5):
        for b in range(5):
            for c in range(5):
                for d in range(5):
                    if (a * d - b * c) % 5 in (1, 4):
                        perms.add(tuple(POINT_LABEL[_mobius(a, b, c, d, LABEL_POINTS[i])] for i in range(6)))
    return tuple(sorted(perms))


A5 = _build()
assert len(A5) == 60
IDENT = tuple(range(6))


def compose(g, h):
    """(g o h)(i) = g(h(i))."""
    return tuple(g[h[i]] for i in range(6))


def inverse(g):
    inv = [0] * 6
    for i, gi in enumerate(g):
        inv[gi] = i
    return tuple(inv)


def order(g):
    k, cur = 1, g
    while cur != IDENT:
        cur, k = compose(g, cur), k + 1
    return k


def nfix(g):
    return sum(1 for i in range(6) if g[i] == i)


def from_oneline(s):
    return tuple(int(ch) for ch in s)


# orbit of the triple {inf,0,1} = labels {0,1,2}
_base = frozenset((0, 1, 2))
ORBIT_O = tuple(sorted({tuple(sorted(g[i] for i in _base)) for g in A5}))
assert len(ORBIT_O) == 10
ALL_TRIPLES = tuple(combinations(range(6), 3))
