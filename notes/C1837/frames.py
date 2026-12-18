"""Secant labels invariant under change of frame."""

from collections import Counter
from functools import cache
from itertools import combinations

from features import a, b, legal, states


def cross(u, v):
    return tuple((u[i - 2] * v[i - 1] - u[i - 1] * v[i - 2]) % 23 for i in range(3))


def norm(u):
    r = pow(next(i for i in u if i), -1, 23)
    return tuple(x * r % 23 for x in u)


@cache
def points(s):
    return tuple([(*divmod(i, 23), 1) for i in sorted(s)] + [(1, 0, 0), (0, 1, 0)])


@cache
def meet(l, m):
    return norm(cross(l, m))


def scores(vs):
    lines = {(i, j): norm(cross(i, j)) for i, j in combinations(vs, 2)}
    losses = {
        e: tuple(
            sorted(
                Counter(
                    meet(l, m)
                    for (u, v), m in lines.items()
                    if u not in e and v not in e
                ).values()
            )
        )
        for e, l in lines.items()
    }
    return [tuple(sorted(v for e, v in losses.items() if p in e)) for p in vs]


def dot(x, y):
    return sum(a * b for a, b in zip(x, y)) % 23


def chart(vs):
    sig = scores(vs)
    single = sorted((score, p) for score, p in zip(sig, vs) if sig.count(score) == 1)
    if len(single) < 4:
        return None
    u, v, w, t = [p for _, p in single[:4]]
    matrix = []
    for l in (cross(v, w), cross(w, u), cross(u, v)):
        scale = pow(dot(l, t), -1, 23)
        matrix.append(tuple(c * scale % 23 for c in l))

    def transform(p):
        return norm([dot(row, p) for row in matrix])

    assert list(map(transform, (u, v, w, t))) == [
        (1, 0, 0),
        (0, 1, 0),
        (0, 0, 1),
        (1, 1, 1),
    ]
    return tuple(sorted(map(transform, vs)))


@cache
def lengths(s):
    """Parities of the numbers of moves left over all complete plays."""
    if not legal[s]:
        return frozenset([0])
    return frozenset(1 - n for x in legal[s] for n in lengths(s | {x}))


@cache
def wins(s):
    return any(not wins(s | {x}) for x in legal[s])


def check():
    """Every even reachable P position has a frame or can be played freely."""
    assert not wins(a) and not wins(b)
    boards = [s for s in states if len(s) % 2 == 0 and legal[s] and not wins(s)]
    classes = set()
    free = []
    for s in boards:
        raw = points(s)
        key = chart(raw)
        # Change all projective coordinates and reverse the input order.
        other = tuple(
            norm((z, (x + z) % 23, (y + x) % 23)) for x, y, z in reversed(raw)
        )
        assert chart(other) == key
        if key is None:
            assert lengths(s) == {0}
            free.append(len(legal[s]))
        else:
            classes.add(key)
    print(len(boards), len(boards) - len(free), len(classes), sorted(free))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    check()
