"""Classify the fields where the paired game's 16- or 17-point arc is complete."""

from itertools import combinations
from math import comb, isqrt

from line import EXTRA, PATH
from rational import det


def prime(n):
    return all(n % p for p in range(2, isqrt(n) + 1))


def ordered_points(q, root):
    square = root * root % q
    return (
        (1, 0, 0),
        (0, 1, 0),
        *((t, pow(t, -1, q), 1) for t in (1, root, square)),
        (2, 2 * pow(square, -1, q) % q, 1),
        *((x, y, 1) for x, y in (*PATH, EXTRA)),
    )


def legal(point, selected, q):
    return all(det(a, b, point) % q for a, b in combinations(selected, 2))


def classify():
    # At least one plane point lies outside all the secants if q >= C(17,2).
    cutoff = comb(17, 2)
    integer_x = [x for x, _ in PATH]
    for p in range(2, isqrt(cutoff - 1) + 1):
        if prime(p):
            # Every proper extension below the cutoff has such a characteristic.
            # A repeated x lies on a chord through the selected vertical infinity.
            assert len({x % p for x in integer_x}) < len(integer_x)

    terminal = {16: [], 17: []}
    for q in range(isqrt(cutoff - 1) + 1, cutoff):
        if not prime(q):
            continue
        for root in range(q):
            if (root * root - root - 1) % q:
                continue
            points = ordered_points(q, root)
            if q == 61:
                assert all(legal(p, points[:i], q) for i, p in enumerate(points[:11]))
                assert not legal(points[11], points[:11], q)
            for i, point in enumerate(points):
                if not legal(point, points[:i], q):
                    break
                size = i + 1
                if size in terminal:
                    # The first two points occupy the line at infinity.
                    remaining = sum(
                        legal((x, y, 1), points[:size], q)
                        for x in range(q)
                        for y in range(q)
                    )
                    if remaining == 0:
                        terminal[size].append((q, root))
    return terminal


if __name__ == "__main__":
    terminals = classify()
    assert terminals == {16: [(29, 6)], 17: [(31, 13)]}
    print("Complete 16-point prefix only at (q, λ) = (29, 6).")
    print("Complete 17-point prefix only at (q, λ) = (31, 13).")
