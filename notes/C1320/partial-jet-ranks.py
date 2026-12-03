"""Check the selector count against matching evaluations on progression subsets."""

from functools import cache
from itertools import combinations
from math import prod


@cache
def matchings(lo, hi):
    if lo == hi:
        return ((),)
    return tuple(
        ((lo, mate),) + left + right
        for mate in range(lo + 1, hi, 2)
        for left in matchings(lo + 1, mate)
        for right in matchings(mate + 1, hi)
    )


def rows(n, positions):
    s = len(positions)
    first = [(1, t) for t in positions] + [(1, 0)] * (n - s)
    second = [(0, 1)] * n
    for degree in range(s + 1):
        for pins in combinations(range(s), degree):
            for word in range(1 << (n - s)):
                tests = first.copy()
                for slot in pins:
                    tests[slot] = second[slot]
                for slot in range(s, n):
                    if word & (1 << (slot - s)):
                        tests[slot] = second[slot]
                yield degree, [
                    prod(tests[a][0] * tests[b][1] - tests[a][1] * tests[b][0]
                         for a, b in matching)
                    for matching in matchings(0, n)
                ]


def ranks(n, positions, prime=1000003):
    basis = {}
    result = [0] * (len(positions) + 1)
    for degree, row in rows(n, positions):
        for i in range(len(row)):
            value = row[i] % prime
            if not value:
                continue
            if i not in basis:
                inverse = pow(value, -1, prime)
                basis[i] = [x * inverse % prime for x in row]
                break
            row = [x - value * y for x, y in zip(row, basis[i])]
        result[degree] = len(basis)
    return tuple(result)


def selector(word):
    """Use the greedy shuffle parse into words 1^a 0^(a+2)."""
    ones_before_zero = []
    ones = 0
    for bit in word:
        if bit:
            ones += 1
        else:
            ones_before_zero.append(ones)
    blocks = len(word) // 2 - ones
    if blocks < 1:
        return not word
    q = 0
    for j in range(1, blocks):
        q = ones_before_zero[q] + 2 * j
    return ones_before_zero[q] == ones


def selector_ranks(n, s):
    by_degree = [0] * (s + 1)
    for mask in range(1 << n):
        word = tuple((mask >> i) & 1 for i in range(n))
        if selector(word):
            by_degree[sum(word[n - s:])] += 1
    return tuple(sum(by_degree[:k]) for k in range(1, s + 2))


if __name__ == "__main__":
    checked = 0
    for n in range(0, 9, 2):
        for s in range(n + 1):
            expected = selector_ranks(n, s)
            assert expected[-1] == len(matchings(0, n)), (n, s, expected)
            for positions in combinations(range(10), s):
                actual = ranks(n, positions)
                assert actual == expected, (n, positions, expected, actual)
                checked += 1
            print(n, s, expected)
    print(f"Verified {checked} position sets with their full jet rank sequences.")
