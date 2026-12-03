"""Replay the quartet-product test on six pinned and four free elliptic slots."""

import json
from itertools import combinations, product
from math import gcd

from sympy import Matrix, factorint
from sympy.matrices.normalforms import hermite_normal_form


def noncrossing(slots):
    if not slots:
        yield ()
        return
    for i in range(1, len(slots), 2):
        for inner in noncrossing(slots[1:i]):
            for outer in noncrossing(slots[i + 1:]):
                yield ((slots[0], slots[i]),) + inner + outer


def bracket(u, v):
    return u[0] * v[1] - u[1] * v[0]


def evaluate(matching, vectors):
    value = 1
    for i, j in matching:
        value *= bracket(vectors[i], vectors[j])
    return value


def word_matrix(slots, bases):
    matchings = list(noncrossing(tuple(range(len(slots)))))
    return Matrix([[evaluate(m, word) for m in matchings]
                   for word in product(*(bases[i] for i in slots))])


def saturated_basis(matrix):
    # The rows generate the lattice of tests on the rational matching span.
    # Its dual consists of exactly the coefficient vectors integral on all tests.
    h = hermite_normal_form(matrix.T)
    basis = matrix * h.T.inv()
    assert all(x.is_Integer for x in basis)
    return basis


def product_matrix(depths, prime):
    slots = tuple(range(10))
    bases = [((1, i), (0, prime ** d)) for i, d in enumerate(depths)]
    words = list(product(range(2), repeat=10))
    columns = []
    for quartet in combinations(range(6), 4):
        sextet = tuple(i for i in slots if i not in quartet)
        four = word_matrix(quartet, bases)
        a, b = four[0, :]  # evaluate on the four prescribed pins
        relation = four * Matrix([b, -a])
        relation /= gcd(*map(int, relation))
        six = saturated_basis(word_matrix(sextet, bases))
        assert six.cols == 5
        for col in range(six.cols):
            column = []
            for word in words:
                q = sum(word[i] << (3 - j) for j, i in enumerate(quartet))
                s = sum(word[i] << (5 - j) for j, i in enumerate(sextet))
                column.append(int(relation[q] * six[s, col]))
            columns.append(column)
    return columns


def pivots(columns, prime):
    basis = {}
    independent = []
    for j, column in enumerate(columns):
        v = [x % prime for x in column]
        for i, row in basis.items():
            if v[i]:
                a = v[i]
                v = [(x - a * y) % prime for x, y in zip(v, row)]
        i = next((k for k, x in enumerate(v) if x), None)
        if i is not None:
            inverse = pow(v[i], -1, prime)
            basis[i] = [(x * inverse) % prime for x in v]
            independent.append(j)
    return list(basis), independent


def standard_certificate():
    columns = product_matrix([0] * 10, 2)
    rows, cols = pivots(columns, 3)
    minor = abs(int(Matrix([[columns[j][i] for j in cols] for i in rows]).det()))
    # The rational rank is at most 26 by the six-pin evaluation theorem.
    # Full rank at every divisor of one maximal minor certifies saturation.
    ranks = {int(p): len(pivots(columns, int(p))[0]) for p in factorint(minor)}
    assert len(rows) == 26 and minor and all(r == 26 for r in ranks.values())
    return {"rows": rows, "columns": cols, "minor_abs": minor,
            "ranks_at_prime_divisors": ranks}


def local_smith_valuations(columns, prime, rank):
    precision = 8
    modulus = prime ** precision
    rows = [[x % modulus for x in c] for c in columns]
    valuations = []
    for v in range(precision):
        while len(valuations) < rank:
            pivot = next(((i, j) for i, row in enumerate(rows)
                          for j, x in enumerate(row) if x % prime), None)
            if pivot is None:
                break
            i, j = pivot
            row = rows.pop(i)
            unit = pow(row[j], -1, modulus)
            for k, other in enumerate(rows):
                factor = other[j] * unit % modulus
                if factor:
                    rows[k] = [(x - factor * y) % modulus
                               for x, y in zip(other, row)]
            valuations.append(v)
        if len(valuations) == rank:
            return valuations
        rows = [[x // prime for x in row] for row in rows]
        modulus //= prime
    raise ValueError("insufficient precision for the rational rank")


def main():
    depths = [4] * 6 + [2] * 4
    ranks = {}
    positive_valuations = {}
    for prime in (2, 3):
        columns = product_matrix(depths, prime)
        ranks[prime] = len(pivots(columns, prime)[0])
        vals = local_smith_valuations(columns, prime, 26)
        assert vals.count(0) == ranks[prime]
        positive_valuations[prime] = [v for v in vals if v]
    assert ranks == {2: 22, 3: 22}
    print(json.dumps({"slopes": list(range(10)), "pins": list(range(6)),
                      "standard": standard_certificate(),
                      "mixed_depths": depths, "mixed_ranks": ranks,
                      "mixed_positive_valuations": positive_valuations}, indent=2))


if __name__ == "__main__":
    main()
