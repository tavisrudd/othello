#!/usr/bin/env python3
"""Exact generating functions for k-thin subsets of a grid. Needs SymPy.

Solves the transfer system in the proof that G_k is rational. A state is the
tuple of numbers of points, row by row from the bottom, among the lowest
min(k+1, placed) points. Usage: transfer.py [largest k, default 3]
"""
import sys

import sympy as sp
from sympy.polys.matrices import DomainMatrix

u, v, x, y, z = sp.symbols("u v x y z")


def steps(state, k):
    """All ways to add one nonempty column: pairs (rows inserted, next state)."""
    out = []

    def walk(i, below, placed, rows, new):
        # i: next old row; below: old points in rows passed; placed: new points so far.
        if below + placed <= k:                             # a new row in this gap
            walk(i, below, placed + 1, rows + (1,), new + 1)
        if i == len(state):
            if placed:
                out.append((new, trim(rows)))
            return
        c = state[i]
        walk(i + 1, below + c, placed, rows + (c,), new)
        if below + c + placed <= k:                         # a point in this old row
            walk(i + 1, below + c, placed + 1, rows + (c + 1,), new)

    def trim(rows):
        kept, left = [], k + 1
        for c in rows:
            if not left:
                break
            kept.append(min(c, left))
            left -= kept[-1]
        return tuple(kept)

    walk(0, 0, 0, (), 0)
    return out


def solve(k):
    index, todo, trans = {(): 0}, [()], {}
    while todo:
        s = todo.pop()
        trans[s] = steps(s, k)
        for _, t in trans[s]:
            if t not in index:
                index[t] = len(index)
                todo.append(t)
    n = len(index)
    K = sp.QQ.frac_field(u, v)
    A = [[K.one if i == j else K.zero for j in range(n)] for i in range(n)]
    for s, ts in trans.items():
        for new, t in ts:
            A[index[s]][index[t]] -= K.convert(u * v**new)
    ones = DomainMatrix([[K.one]] * n, (n, 1), K)
    F = DomainMatrix(A, (n, n), K).lu_solve(ones).to_Matrix()[0, 0]
    G = F.subs({u: x / (1 - x), v: y / (1 - y)}, simultaneous=True) / ((1 - x) * (1 - y))
    num, den = sp.fraction(sp.cancel(sp.together(G)))
    c = sp.Poly(den, x, y).coeff_monomial((0, 0))
    return n, sp.expand(num / c), sp.expand(den / c)


def series(num, den, size):
    nm = dict(sp.Poly(num, x, y).terms())
    dn = {m: c for m, c in sp.Poly(den, x, y).terms() if m != (0, 0)}
    T = {}
    for a in range(size + 1):
        for b in range(size + 1):
            T[a, b] = nm.get((a, b), 0) - sum(
                c * T[a - i, b - j] for (i, j), c in dn.items() if i <= a and j <= b)
    return T


def brute(k, m, n):
    cells = [(i, j) for i in range(m) for j in range(n)]
    low = [sum(1 << b for b, e in enumerate(cells) if e != c and e[0] <= c[0] and e[1] <= c[1])
           for c in cells]
    return sum(all(not A >> i & 1 or (A & low[i]).bit_count() <= k for i in range(m * n))
               for A in range(1 << m * n))


if __name__ == "__main__":
    s, t = 1 - x - y, x * y
    stated = {0: s, 1: s**2 + s * t - t, 2: s**4 + s**3 * t - s**2 * t - s * t - t**2}
    for k in range((int(sys.argv[1]) if len(sys.argv) > 1 else 3) + 1):
        n, num, den = solve(k)
        assert n == 2 ** (k + 1)
        if k in stated:
            assert sp.expand(den - stated[k]) == 0
        T = series(num, den, 4)
        assert all(T[a, b] == brute(k, a, b) for a in range(5) for b in range(5))
        diag = sp.Poly(den.subs({x: z, y: z}, simultaneous=True), z)
        numd = sp.Poly(num.subs({x: z, y: z}, simultaneous=True), z)
        assert diag.gcd(numd).degree() == 0
        root = min(sp.re(w) for w in diag.nroots(n=20) if abs(sp.im(w)) < 1e-12 and sp.re(w) > 0)
        ck = -2 * sp.log(root, 2).evalf(12)
        gap = (sp.pi * sp.sqrt(sp.Rational(k + 1, 3)) - ck * sp.log(2)).evalf(4)
        print(f"k={k} states={n} denominator degree={sp.Poly(den, x, y).total_degree()} "
              f"c_k={ck} gap={gap}")
        print("  denominator:", den)
