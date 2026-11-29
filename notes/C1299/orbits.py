"""The golden-ratio six-arc and its projective action over prime fields."""

from collections import deque
from itertools import combinations


def finite_seed(q):
    root = next(t for t in range(q) if (t * t - t - 1) % q == 0)
    s = root * root % q
    points = tuple(t * q + pow(t, -1, q) for t in (1, root, s))
    fixed = 2 * q + (2 * pow(s, -1, q) % q)
    return root, points, fixed


def legal(q, seed):
    cells = [divmod(p, q) for p in seed]
    pairs = list(combinations(cells, 2))
    return {
        q * x + y
        for x in range(q)
        for y in range(q)
        if all(x != u and y != v for u, v in cells)
        and all(((x - u) * (t - v) - (y - v) * (s - u)) % q for (u, v), (s, t) in pairs)
    }


def generators(q, root):
    s = root * root % q

    def conic(p, a, b, c, d):
        x, y = divmod(p, q)
        k = pow((a * c * x + b * d * y + a * d + b * c) % q, -1, q)
        return (
            q * ((k * (a * a * x + b * b * y + 2 * a * b)) % q)
            + (k * (c * c * x + d * d * y + 2 * c * d)) % q
        )

    def turn(p):
        x, y = divmod(p, q)
        return q * ((root + 2 - x) % q) + (3 - root - y) % q

    return lambda p: conic(p, 0, s, -1, s), lambda p: conic(p, -1, s, 0, 1), turn


def all_orbits(q):
    root, pentad, fixed = finite_seed(q)
    seed = (*pentad, fixed)
    menu = sorted(legal(q, seed))
    maps = [{p: f(p) for p in menu} for f in generators(q, root)]
    assert all(set(g.values()) == set(menu) for g in maps)
    todo = set(menu)
    groups = []
    while todo:
        a = min(todo)
        orbit = {a}
        queue = deque([a])
        while queue:
            p = queue.popleft()
            for g in maps:
                if g[p] not in orbit:
                    orbit.add(g[p])
                    queue.append(g[p])
        assert orbit <= todo
        todo -= orbit
        groups.append(sorted(orbit))
    return seed, groups
