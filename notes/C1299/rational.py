"""A common rational arc with the same labeled secant incidences in both fields."""

from itertools import combinations, permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "C1298"))
from openings import frame_responses
from orbits import legal

POINTS = (
    (1, 0, 0),
    (0, 1, 0),
    (0, 0, 1),
    (1, 1, 1),
    (-1, -5, 5),
    (1, 3, 2),
    (-2, 2, 1),
)


def cross(a, b):
    return tuple(
        a[(i + 1) % 3] * b[(i + 2) % 3] - a[(i + 2) % 3] * b[(i + 1) % 3]
        for i in range(3)
    )


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def det(a, b, c):
    return dot(a, cross(b, c))


def cells(q):
    return tuple(
        (x * pow(z, -1, q) % q) * q + y * pow(z, -1, q) % q for x, y, z in POINTS[2:]
    )


def frame_image(q, frame, p):
    a, b, c, d = frame
    lines = [cross(b, c), cross(c, a), cross(a, b)]
    v = [dot(line, p) * pow(dot(line, d), -1, q) % q for line in lines]
    k = pow(next(t for t in v if t), -1, q)
    return tuple(k * t % q for t in v)


def stabilizer(q, points):
    def rest(frame):
        return sorted(frame_image(q, frame, p) for p in points if p not in frame)

    target = rest(points[:4])
    return sum(rest(f) == target for f in permutations(points, 4))


def check_future_pairs():
    pairs = {29: ((-4, -3), (2, -4)), 31: ((-4, -2), (3, -4))}
    for blocked_at, (p, r) in pairs.items():
        assert det((*p, 1), (*r, 1), (1, 1, 1)) == blocked_at
        for q in (29, 31):

            def encode(xy):
                return (xy[0] % q) * q + xy[1] % q

            seed = cells(q)
            assert {encode(p), encode(r)} <= legal(q, seed)
            assert (encode(r) in legal(q, (*seed, encode(p)))) == (q != blocked_at)


def incidence_control():
    check_future_pairs()
    assert cells(29)[2:4] in frame_responses((0, 30, 310, 82))
    result = {}
    for k in (6, 7):
        pts = POINTS[:k]
        assert all(det(*t) % q for t in combinations(pts, 3) for q in (29, 31))
        chords = [cross(a, b) for a, b in combinations(pts, 2)]
        determinants = [det(*t) for t in combinations(chords, 3)]
        assert all((d % 29 == 0) == (d == 0) == (d % 31 == 0) for d in determinants)
        groups = [stabilizer(q, pts) for q in (29, 31)]
        assert groups == [1, 1]
        menus = [len(legal(q, cells(q)[: k - 2])) for q in (29, 31)]
        assert menus[1] - menus[0] == 2 * (61 - len(chords))
        result[k] = dict(
            legal_moves=menus,
            chords=len(chords),
            incidence_tests=len(determinants),
            concurrent_triples=sum(d % 29 == 0 for d in determinants),
            stabilizers=groups,
        )
    return result
