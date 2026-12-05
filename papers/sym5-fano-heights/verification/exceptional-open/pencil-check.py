#!/usr/bin/env python3
"""Check determinant minors by Hessenberg similarity and a recurrence."""

import json
from pathlib import Path

from flint import nmod_poly

from pencil import COLUMNS, PIVOT, PRIME, ROWS, combine, geometry, mat, matrices

HERE = Path(__file__).resolve().parent


def charpoly_hessenberg(matrix):
    """Compute a characteristic polynomial without FLINT's charpoly routine."""
    size = len(matrix)
    a = [[int(value) for value in row] for row in matrix]
    for column in range(size - 2):
        pivot = next((i for i in range(column + 1, size) if a[i][column]), None)
        if pivot is None:
            continue
        first = column + 1
        if pivot != first:
            a[first], a[pivot] = a[pivot], a[first]
            for row in a:
                row[first], row[pivot] = row[pivot], row[first]
        inverse = pow(a[first][column], -1, PRIME)
        for i in range(first + 1, size):
            factor = a[i][column] * inverse % PRIME
            if factor:
                target, source = a[i], a[first]
                for j in range(column, size):
                    target[j] = (target[j] - factor * source[j]) % PRIME
                for row in a:
                    row[first] = (row[first] + factor * row[i]) % PRIME

    # Leading principal determinants, with coefficients in ascending order.
    polynomials = [[1]]
    for i in range(size):
        previous = polynomials[-1]
        current = [0] * (i + 2)
        for k, value in enumerate(previous):
            current[k] = (current[k] - a[i][i] * value) % PRIME
            current[k + 1] = (current[k + 1] + value) % PRIME
        product = 1
        for j in range(i - 1, -1, -1):
            product = product * a[j + 1][j] % PRIME
            factor = a[j][i] * product % PRIME
            if factor:
                for k, value in enumerate(polynomials[j]):
                    current[k] = (current[k] - factor * value) % PRIME
        polynomials.append(current)
    return polynomials[-1]


def main():
    data = json.loads((HERE / "pencil-certificate.json").read_text())
    assert data["field"] == PRIME
    assert data["coordinate"] == "x=t-3" and data["pivot_t"] == PIVOT
    assert data["infinity_rank"] == COLUMNS
    assert len(data["minors"]) == 42
    left, right = matrices()
    existing, _ = geometry.matrices()
    assert combine(left, right, 5) == existing
    pivot = combine(left, right, PIVOT)
    gcd = None
    for index, item in enumerate(data["minors"]):
        ids = item["rows"]
        assert len(ids) == len(set(ids)) == COLUMNS
        assert all(0 <= i < ROWS for i in ids)
        a = mat([pivot[i] for i in ids])
        b = mat([right[i] for i in ids])
        determinant = int(a.det())
        assert determinant and determinant == item["det_at_pivot"]
        characteristic = charpoly_hessenberg(a.solve(b).tolist())
        actual = [
            determinant * characteristic[COLUMNS - i] * (-1) ** i % PRIME
            for i in range(COLUMNS + 1)
        ]
        while actual and actual[-1] == 0:
            actual.pop()
        assert actual == item["polynomial"], index
        polynomial = nmod_poly(actual, PRIME)
        gcd = polynomial if gcd is None else gcd.gcd(polynomial)
    assert [int(gcd[i]) for i in range(gcd.degree() + 1)] == data["gcd"]

    assert gcd.degree() == 90

    # Substitute t=x+3 into the stated singular-parameter polynomial.
    x = nmod_poly([0, 1], PRIME)
    t = x + PIVOT
    allowed = t * (t + 6) * (t * t - 3 * t - 9) * (7 * t * t + 3 * t + 9)
    while gcd.degree() > 0:
        divisor = gcd.gcd(allowed)
        assert divisor.degree() > 0
        gcd = gcd // divisor
    assert mat(right).rank() == COLUMNS
    print("PASS: 42 minors, expected gcd support, infinity rank 210")


if __name__ == "__main__":
    main()
