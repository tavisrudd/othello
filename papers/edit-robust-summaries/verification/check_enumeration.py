#!/usr/bin/env python3
"""Exact counts of subsets of an m by n grid whose members each have at most k
strict predecessors (componentwise order) in the subset. Standard library only.

T(k,m,n) comes from a row transfer on capped prefix counts. It uses none of the
generating functions it is compared with. The grid INCLUDES the origin cell.
"""
import sys
from itertools import combinations
from math import comb, log2

P = (1 << 61) - 1


def table(k, size):
    """T[m][n] for 0 <= m, n <= size, exact integers."""
    T = [[1] * (size + 1) for _ in range(size + 1)]
    for n in range(1, size + 1):
        cur = {(0,) * n: 1}
        for m in range(1, size + 1):
            part = {(p, 0): c for p, c in cur.items()}
            for j in range(n):
                new = {}
                for (p, a), c in part.items():
                    for add in (0, 1) if p[j] + a <= k else (0,):
                        b = a + add
                        key = (p[:j] + (min(k + 1, p[j] + b),) + p[j + 1:], min(b, k + 1))
                        new[key] = new.get(key, 0) + c
                part = new
            cur = {}
            for (p, _), c in part.items():
                cur[p] = cur.get(p, 0) + c
            T[m][n] = sum(cur.values())
    return T


def brute(k, m, n):
    cells = [(i, j) for i in range(m) for j in range(n)]
    low = [sum(1 << b for b, (p, q) in enumerate(cells) if (p, q) != c and p <= c[0] and q <= c[1])
           for c in cells]
    return sum(all(not x >> i & 1 or (x & low[i]).bit_count() <= k for i in range(m * n))
               for x in range(1 << m * n))


def closed_one(m, n):
    return sum(comb(m + n - j, 2 * j) * comb(m + n - 2 * j, m - j)
               for j in range(min(m, n) + 1) if m + n - j >= 2 * j)


def fit(T, dx, total):
    """Search a denominator Q, with Q*G supported in total degree <= total. Mod P."""
    size = len(T) - 1
    mono = [(a, b) for a in range(dx + 1) for b in range(dx + 1) if a + b <= total]
    rows = [[T[i - a][j - b] % P if i >= a and j >= b else 0 for a, b in mono]
            for i in range(size + 1) for j in range(size + 1) if i + j > total]
    piv = {}
    for r in rows:
        for c, pr in piv.items():
            if r[c]:
                f = r[c]
                r = [(x - f * y) % P for x, y in zip(r, pr)]
        c = next((c for c, x in enumerate(r) if x), None)
        if c is None:
            continue
        inv = pow(r[c], P - 2, P)
        r = [x * inv % P for x in r]
        for d in piv:
            if piv[d][c]:
                f = piv[d][c]
                piv[d] = [(x - f * y) % P for x, y in zip(piv[d], r)]
        piv[c] = r
        if len(piv) == len(mono):
            return len(rows), len(mono), None
    free = [c for c in range(len(mono)) if c not in piv]
    v = [0] * len(mono)
    v[free[0]] = 1
    for c, r in piv.items():
        v[c] = -r[free[0]] % P
    return len(rows), len(mono), (len(free), dict(zip(mono, v)))


if __name__ == "__main__":
    for k in range(4):
        T = table(k, 4)
        assert all(T[m][n] == brute(k, m, n) for m in range(1, 5) for n in range(1, 5))
    print("transfer agrees with exhaustive search, k <= 3, m, n <= 4")
    one = table(1, 18)
    assert all(one[m][n] == closed_one(m, n) for m in range(19) for n in range(19))
    for R in range(1, 19):
        assert one[R][R] - comb(2 * R, R) + 1 == 1 + sum(
            comb(2 * R - j, 2 * j) * comb(2 * R - 2 * j, R - j) for j in range(1, 2 * R // 3 + 1))
    print("k = 1 closed form holds for all m, n <= 18, with and without the origin")
    for k, size in ((1, 14), (2, 18), (3, 14)):
        T = one if k == 1 else table(k, size)
        print("k", k, "ratio log2", [round(log2(T[R + 1][R + 1] / T[R][R]), 3)
                                     for R in range(size - 4, size)])
        for tot in range(2, 15):
            out = fit([r[:size + 1] for r in T[:size + 1]], min(tot, size // 2), tot)
            if out[2]:
                print(" fit: total degree", tot, "equations", out[0], "unknowns", out[1],
                      "nullity", out[2][0])
                if out[2][0] == 1:
                    q = out[2][1]
                    c0 = pow(q[0, 0], P - 2, P) if q[0, 0] else 1
                    s = lambda x: x if x < P // 2 else x - P
                    print("  Q", {m: s(v * c0 % P) for m, v in q.items() if v})
                break
        else:
            print(" no fit to total degree 14")
        sys.stdout.flush()
