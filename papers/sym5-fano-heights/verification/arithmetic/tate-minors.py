#!/usr/bin/env python3
from itertools import combinations
from math import comb, gcd
from functools import reduce
from fractions import Fraction


def det(a):
    a = [r[:] for r in a]
    n = len(a)
    prev = 1
    sign = 1
    for k in range(n - 1):
        if not a[k][k]:
            j = next((j for j in range(k + 1, n) if a[j][k]), None)
            if j is None:
                return 0
            a[k], a[j] = (a[j], a[k])
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                q, r = divmod(a[i][j] * pivot - a[i][k] * a[k][j], prev)
                assert r == 0
                a[i][j] = q
        for i in range(k + 1, n):
            a[i][k] = 0
        prev = pivot
    return sign * a[-1][-1]


def index(m):
    return reduce(
        gcd,
        (
            abs(det([[row[j] for j in cols] for row in m]))
            for cols in combinations(range(len(m[0])), 5)
        ),
        0,
    )


def inverse(M):
    n = len(M)
    a = [
        [Fraction(x) for x in r] + [Fraction(i == j) for j in range(n)]
        for i, r in enumerate(M)
    ]
    for i in range(n):
        d = a[i][i]
        assert d
        a[i] = [x / d for x in a[i]]
        for j in range(n):
            if j != i:
                d = a[j][i]
                a[j] = [x - d * y for x, y in zip(a[j], a[i])]
    return [r[n:] for r in a]


def trans(M):
    return [list(c) for c in zip(*M)]


A = [[comb(j, i) * 3 ** (j - i) if i < j else 0 for j in range(1, 6)] for i in range(5)]


def main():
    print("unit residue:", pow(-199794688 % 11, -1, 11))
    print("inertia matrix:", A)
    print("raw order:", abs(det(A)))
    for b in (0, 1):
        F = [
            [
                comb(j, i) * 11 ** (5 - j) * b ** (j - i) if i <= j else 0
                for j in range(5)
            ]
            for i in range(5)
        ]
        D = [[F[i][j] - (1331 if i == j else 0) for j in range(5)] for i in range(5)]
        n = index([A[i] + D[i] for i in range(5)])
        print(
            "b =",
            b,
            "fixed order:",
            n,
            "local indices:",
            {
                p: next((p**k for k in range(30) if n % p ** (k + 1)), None)
                for p in (2, 3, 5, 7)
            },
        )
    U = [
        [comb(j, i) * 3 ** (j - i) if i <= j else 0 for j in range(6)] for i in range(6)
    ]
    Ui = trans(inverse(U))
    Ad = [[int(Ui[i][j] - (i == j)) for j in range(5)] for i in range(1, 6)]
    print("dual raw order:", abs(det(Ad)))
    for b in (0, 1):
        F = [
            [
                Fraction(comb(j, i) * 11 ** (5 - j) * b ** (j - i), 121)
                if i <= j
                else 0
                for j in range(6)
            ]
            for i in range(6)
        ]
        Fi = trans(inverse(F))
        D = [[11**2 * (Fi[i][j] - (i == j)) for j in range(1, 6)] for i in range(1, 6)]
        assert all((x.denominator == 1 for row in D for x in row))
        D = [[int(x) for x in row] for row in D]
        n = index([Ad[i] + D[i] for i in range(5)])
        print(
            "dual b =",
            b,
            "fixed prime-to-11 order:",
            n,
            "local indices:",
            {
                p: next((p**k for k in range(30) if n % p ** (k + 1)), None)
                for p in (2, 3, 5, 7)
            },
        )


if __name__ == "__main__":
    main()
