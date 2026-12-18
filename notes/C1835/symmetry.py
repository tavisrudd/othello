"""Normalize at the line of four and compare pointed deletions."""

import json
from collections import Counter
from itertools import permutations
from pathlib import Path


def chart(i):
    x, y, z = (*divmod(i, 23), 1) if i >= 0 else (int(i == -1), int(i == -2), 0)
    d = pow(2 * y - 3 * x - 17 * z, -1, 23)
    return x * d % 23, z * d % 23


def coords(p, a, b, c):
    x, y = p[0] - a[0], p[1] - a[1]
    u, v = b[0] - a[0], b[1] - a[1]
    r, s = c[0] - a[0], c[1] - a[1]
    inv = pow(u * s - v * r, -1, 23)
    return (x * s - y * r) * inv % 23, (u * y - v * x) * inv % 23


def canon(s, w):
    other = [chart(i) for i in s]
    return min(
        tuple(sorted(coords(p, chart(w), b, c) for p in other))
        for b, c in permutations(other, 2)
    )


if __name__ == "__main__":
    rows = json.loads(Path(__file__).with_name("line.json").read_text())["cases"]
    u = [0, 24, 58, 77, 98, 237, 410, 333, 171, 423, 496, 199, -1, -2]
    group = {}
    for w in u:
        k = canon([v for v in u if v != w], w)
        group.setdefault(k, []).append(w)
    counts = Counter(canon(s + [-1, -2], w) for s, w, n, d in rows if d == 4)
    assert {tuple(group[k]): v for k, v in counts.items()} == {
        (423, -2): 4,
        (237, 410): 5,
    }
    # Independently compare all 14 choices of origin at each endpoint.
    expected = Counter({k: len(v) for k, v in group.items()})
    for t in {tuple(sorted(s + [w])) for s, w, n, d in rows if d == 4}:
        full = list(t) + [-1, -2]
        assert Counter(canon([i for i in full if i != w], w) for w in full) == expected
    print("Nine deletions, two pointed classes (4+5), one endpoint class")
