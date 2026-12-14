#!/usr/bin/env python3
"""Exact finite images of strand-deletion subgroups at t=-1."""

import argparse
from collections import Counter
import json
from pathlib import Path


def identity(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def product(a, b, mask):
    columns = tuple(zip(*b))
    return tuple(
        tuple(sum(x * y for x, y in zip(row, col)) & mask for col in columns)
        for row in a
    )


def key(matrix, unit):
    """First nonzero bit of g-I, with depth first and row order second."""
    pivot = None
    for i, (row, unit_row) in enumerate(zip(matrix, unit)):
        for j, (entry, diagonal) in enumerate(zip(row, unit_row)):
            difference = entry - diagonal
            if difference:
                item = ((difference & -difference).bit_length() - 1, i, j)
                if pivot is None or item < pivot:
                    pivot = item
    return pivot


class Sifter:
    def __init__(self, unit, mask):
        self.unit = unit
        self.mask = mask
        self.basis = {}

    def insert(self, g, inverse):
        while (pivot := key(g, self.unit)) is not None:
            assert pivot[0] >= 1
            if pivot not in self.basis:
                self.basis[pivot] = g, inverse
                return
            base, undo = self.basis[pivot]
            g = product(g, undo, self.mask)
            inverse = product(base, inverse, self.mask)

    def close(self):
        # Each insertion appends one basis element. Process it against
        # every earlier insertion, and process its square.
        index = 0
        while index < len(self.basis):
            basis = list(self.basis.values())
            a, a_inverse = basis[index]
            self.insert(product(a, a, self.mask),
                        product(a_inverse, a_inverse, self.mask))
            for b, b_inverse in basis[:index]:
                pair, inverse = bracket(a, a_inverse, b, b_inverse, self.mask)
                if pair is not None:
                    self.insert(pair, inverse)
            index += 1


def bracket(a, a_inverse, b, b_inverse, mask):
    ab = product(a, b, mask)
    ba = product(b, a, mask)
    if ab == ba:
        return None, None
    return (
        product(product(ab, a_inverse, mask), b_inverse, mask),
        product(product(ba, b_inverse, mask), a_inverse, mask),
    )


def half_twist(unit, i, mask, inverse=False):
    rows = [list(row) for row in unit]
    block = ((0, 1), (-1, 2)) if inverse else ((2, -1), (1, 0))
    for a in range(2):
        for b in range(2):
            rows[i + a][i + b] = block[a][b] & mask
    return tuple(map(tuple, rows))


def fan(unit, mask):
    positive = [half_twist(unit, i, mask) for i in range(len(unit) - 1)]
    negative = [half_twist(unit, i, mask, True) for i in range(len(unit) - 1)]
    for i, (a, b) in enumerate(zip(positive, negative)):
        assert product(a, b, mask) == unit
        if i:
            c = positive[i - 1]
            assert product(product(a, c, mask), a, mask) == product(
                product(c, a, mask), c, mask
            )
    square = product(positive[0], positive[0], mask)
    inverse_square = product(negative[0], negative[0], mask)
    conjugator = undo = unit
    for i in range(len(positive)):
        if i:
            conjugator = product(positive[i], conjugator, mask)
            undo = product(undo, negative[i], mask)
        g = product(product(conjugator, square, mask), undo, mask)
        inverse = product(product(conjugator, inverse_square, mask), undo, mask)
        assert product(g, inverse, mask) == unit
        assert key(g, unit)[0] == 1
        yield g, inverse


def recognize(g, s):
    """Read the normalized tensor by solving in the ordered fan basis."""
    r = len(g) - 1
    scale = 1 << s
    if any((a - (i == j)) % scale for i, row in enumerate(g)
           for j, a in enumerate(row)):
        return False
    # v_j = e_0 + 2(e_1 + ... + e_{j-1}) + e_j,
    # <x,v_j> = x_0 - x_j. Back substitute in the lower right block.
    b = [[0] * r for _ in range(r)]
    for i in reversed(range(r)):
        for j in range(r):
            b[i][j] = ((i == j) - g[i+1][j+1]) // scale - 2 * sum(
                b[h][j] for h in range(i+1, r))
    for i in range(r):
        for j in range(r):
            if (i >= s or j >= s) and b[i][j] % 2:
                return False
            if i >= s and j >= s and b[i][j] % 4:
                return False
        if i >= s:
            if (b[i][i] - (2 * b[0][i] if s == 1 else 0)) % 8:
                return False
        elif s >= 2 and (b[i][i] - (2 * b[0][1] if s == 2 else 0)) % 4:
            return False
    upper = sum(sum(row[i+1:]) for i, row in enumerate(b))
    if s == 3:
        return (upper - 2 * b[0][2]) % 4 == 0
    return s < 3 or upper % 2 == 0


def probe(group, s, maximum_depth):
    """Compare the entry criterion with exact sifting on ambient elements."""
    unit, mask = group.unit, group.mask
    n = len(unit)
    anchor = unit
    for a, _ in group.basis.values():
        anchor = product(anchor, a, mask)
    counts = [0, 0]
    for bits in range(1, 1 << (n - 1)):
        x = [bits >> i & 1 for i in range(n - 1)]
        v = [sum(x)] + [a + 2 * sum(x[i+1:]) for i, a in enumerate(x)]
        f = [sum(x)] + [-a for a in x]
        for depth in range(1, maximum_depth + 1):
            t = tuple(tuple((unit[i][j] + (1 << depth)*v[i]*f[j]) & mask
                            for j in range(n)) for i in range(n))
            for g in (t, product(anchor, t, mask)):
                guess = recognize(g, s)
                remainder = g
                while (p := key(remainder, unit)) in group.basis:
                    remainder = product(remainder, group.basis[p][1], mask)
                if guess != (remainder == unit):
                    raise ValueError((n, s, bits, depth, g))
                counts[guess] += 1
    return counts


def calculate(n, k, maximum_depth, reverse=False):
    unit = identity(n)
    mask = (1 << (maximum_depth + 1)) - 1
    generators = list(fan(unit, mask))
    required = (1 << (k - 1)) - 1
    order = list(range(n - 1))
    if reverse:
        order.reverse()
    group = Sifter(unit, mask)
    surviving_words = Counter()

    def collect(g, undo, support, weight):
        missing = (required & ~support).bit_count()
        if not missing:
            if not recognize(g, k-1):
                raise ValueError(("rejected fan word", n, k, weight, g))
            group.insert(g, undo)
            surviving_words[weight] += 1
        if weight == maximum_depth:
            return
        for i in order:
            next_support = support | (1 << i)
            if (required & ~next_support).bit_count() > maximum_depth - weight - 1:
                continue
            child, child_inverse = bracket(g, undo, *generators[i], mask)
            if child is not None:
                collect(child, child_inverse, next_support, weight + 1)

    for i in order:
        collect(*generators[i], 1 << i, 1)
    group.close()
    counts = Counter(depth for depth, _, _ in group.basis)
    return ([counts[d] for d in range(1, maximum_depth + 1)],
            [surviving_words[d] for d in range(1, maximum_depth + 1)],
            probe(group, k-1, maximum_depth))


def expected(n, k):
    r = n - 1
    s = k - 1
    q = r - s
    dimension = n * r // 2
    if s == 1:
        return [1, r, dimension - r + 1, dimension]
    first = s * (s - 1) // 2 - (s >= 3)
    second = r * (r - 1) // 2 - q * (q - 1) // 2 - (s == 3)
    result = [0] * (s - 1) + [first, second, dimension - q]
    if q:
        result.append(dimension)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    rows = []
    for n in (5, 6):
        for k in range(2, n + 1):
            predicted = expected(n, k)
            dimensions, words, tests = calculate(n, k, len(predicted))
            if dimensions != predicted:
                raise SystemExit(f"n={n} k={k}: {dimensions=} != {predicted=}")
            assert calculate(n, k, len(predicted), reverse=True) == (dimensions, words, tests)
            rows.append(dict(n=n, k=k, modulus=1 << (len(predicted) + 1),
                             dimensions=dimensions, surviving_fan_words=words,
                             rejected=tests[0], accepted=tests[1]))
    output = json.dumps(dict(schema=2, cases=rows), indent=2, sort_keys=True) + "\n"
    if args.check:
        assert Path(__file__).with_suffix(".json").read_text() == output
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
