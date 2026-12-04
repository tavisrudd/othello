#!/usr/bin/env python3
"""Native finite-field rank checks of p-adic elimination, both lattices."""

from fractions import Fraction
from math import comb
import subprocess, sys, io, contextlib
import check


def val(x, p):
    x = Fraction(x)
    assert x.denominator % p
    return x.numerator * pow(x.denominator, -1, p) % p


def rank(M, p):
    data = " ".join(str(val(x, p)) for row in M for x in row)
    out = subprocess.run(
        [sys.argv[1]],
        input=f"{p} {len(M)} {len(M[0])} {data}\n",
        text=True,
        capture_output=True,
        check=True,
    )
    return int(out.stdout)


def digits(M, p):
    M = [[Fraction(x) for x in row] for row in M]
    counts = []
    while M:
        r = rank(M, p)
        counts.append(r)
        found = 0
        while found < r:
            i, j = next(
                (i, j)
                for i in range(found, len(M))
                for j in range(found, len(M[0]))
                if val(M[i][j], p)
            )
            M[found], M[i] = M[i], M[found]
            for row in M:
                row[found], row[j] = row[j], row[found]
            z = M[found][found]
            for i in range(found + 1, len(M)):
                a = M[i][found] / z
                for j in range(found + 1, len(M[0])):
                    M[i][j] -= a * M[found][j]
                M[i][found] = 0
            found += 1
        M = [[x / p for x in row[r:]] for row in M[r:]]
        assert all(x.denominator % p for row in M for x in row)
        assert len(counts) < 20
    return counts


U = [[comb(j, i) * 3 ** (j - i) if i <= j else 0 for j in range(6)] for i in range(6)]
Ui = check.trans(check.inverse(U))
Ad = [[Ui[i][j] - (i == j) for j in range(5)] for i in range(1, 6)]
for b in (0, 1):
    F = [
        [
            Fraction(comb(j, i) * 11 ** (5 - j) * b ** (j - i), 121) if i <= j else 0
            for j in range(6)
        ]
        for i in range(6)
    ]
    D = [[121 * F[i][j] - 1331 * (i == j) for j in range(5)] for i in range(5)]
    Fi = check.trans(check.inverse(F))
    Dd = [[121 * (Fi[i][j] - (i == j)) for j in range(1, 6)] for i in range(1, 6)]
    for label, A, C in [("ordinary", check.A, D), ("dual", Ad, Dd)]:
        for p in (2, 3, 5, 7):
            raw = digits(A, p)
            fixed = digits([A[i] + C[i] for i in range(5)], p)
            v = lambda a: sum(i * n for i, n in enumerate(a))
            print(
                f"{label} b={b} p={p} raw_ranks={raw} fixed_ranks={fixed} raw={p ** v(raw)} fixed={p ** v(fixed)}"
            )

print("stacked simultaneous-invariance cross-check")
for b in (0, 1):
    F = [
        [
            Fraction(comb(j, i) * 11 ** (5 - j) * b ** (j - i), 121) if i <= j else 0
            for j in range(6)
        ]
        for i in range(6)
    ]
    Ui = check.trans(check.inverse(U))
    Fi = check.trans(check.inverse(F))
    for label, inertia, frobenius in (
        ("ordinary", U, F),
        ("dual", Ui, [[11 * x for x in row] for row in Fi]),
    ):
        # Transpose the vertical stack to keep six rows for rank elimination.
        stack = [
            [inertia[j][i] - (i == j) for j in range(6)]
            + [frobenius[j][i] - (i == j) for j in range(6)]
            for i in range(6)
        ]
        for p in (2, 3, 5, 7):
            counts = digits(stack, p)
            exponent = sum(i * count for i, count in enumerate(counts))
            total = p**exponent
            line = 1
            residual = 1330
            while residual % p == 0:
                residual //= p
                line *= p
            assert total % line == 0
            print(
                f"{label} b={b} p={p} stacked_ranks={counts} "
                f"total={total} line={line} quotient={total // line}"
            )

print("Dummigan-Watkins reduced equations (3) and (4)")
for b in (0, 1):
    F = [
        [
            Fraction(comb(j, i) * 11 ** (5 - j) * b ** (j - i), 121) if i <= j else 0
            for j in range(6)
        ]
        for i in range(6)
    ]
    dual_u = check.trans(check.inverse(U))
    dual_f = [[11 * x for x in row] for row in check.trans(check.inverse(F))]
    for label, inertia, frobenius, indices, inertia_rows in (
        ("ordinary", U, F, range(1, 6), range(5)),
        ("dual", dual_u, dual_f, range(5), range(1, 6)),
    ):
        equations = [
            [inertia[i][j] - (i == j) for i in inertia_rows]
            + [frobenius[i][j] - (i == j) for i in indices]
            for j in indices
        ]
        for p in (2, 3, 5, 7):
            counts = digits(equations, p)
            exponent = sum(i * count for i, count in enumerate(counts))
            print(f"{label} b={b} p={p} ranks={counts} index={p**exponent}")
