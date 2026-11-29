"""Projective frames, stabilizers and legal cells over the prime field of order 29."""

from itertools import combinations, permutations

Q = 29
PENTAD = tuple(t * Q + pow(t, -1, Q) for t in (1, 6, 7))
FIXED = 2 * Q + 21
INFINITY = ((1, 0, 0), (0, 1, 0))
FRAME = (*INFINITY, (0, 0, 1), (1, 1, 1))


def legal(seed):
    points = [divmod(p, Q) for p in seed]
    pairs = list(combinations(points, 2))
    return {
        x * Q + y
        for x in range(Q)
        for y in range(Q)
        if all(x != u and y != v for u, v in points)
        and all(
            (x - u) * (b - v) % Q != (y - v) * (a - u) % Q for (u, v), (a, b) in pairs
        )
    }


def normalize(point):
    scale = pow(next(v for v in point if v % Q), -1, Q)
    return tuple(v * scale % Q for v in point)


def homogeneous(cell):
    return normalize((*divmod(cell, Q), 1))


def cross(a, b):
    return tuple(
        (a[(i + 1) % 3] * b[(i + 2) % 3] - a[(i + 2) % 3] * b[(i + 1) % 3]) % Q
        for i in range(3)
    )


def dot(a, b):
    return sum(x * y for x, y in zip(a, b)) % Q


def frame_map(anchors):
    """Unique projectivity taking the ordered anchors to the standard frame."""
    a, b, c, d = anchors
    rows = (cross(b, c), cross(c, a), cross(a, b))
    scales = tuple(pow(dot(row, d), -1, Q) for row in rows)
    return lambda p: normalize(tuple(dot(row, p) * k for row, k in zip(rows, scales)))


def frame_images(arc):
    for anchors in permutations(arc, 4):
        image = frame_map(anchors)
        yield image, tuple(sorted(image(p) for p in arc if p not in anchors))


def fixed_six_orbits():
    seed = (*PENTAD, FIXED)
    arc = (*INFINITY, *map(homogeneous, seed))
    reference = frame_map(arc[:4])
    rest = tuple(sorted(reference(p) for p in arc[4:]))
    menu = sorted(legal(seed))
    inverse = {reference(homogeneous(p)): p for p in menu}
    # Every stabilizer element is specified by its action on an ordered frame.
    group = [
        {p: inverse[image(homogeneous(p))] for p in menu}
        for image, other in frame_images(arc)
        if other == rest
    ]
    assert len(group) == len({tuple(g.values()) for g in group}) == 60
    assert all(set(g.values()) == set(menu) for g in group)
    remaining = set(menu)
    representatives = []
    while remaining:
        p = min(remaining)
        orbit = {g[p] for g in group}
        assert p in orbit and orbit <= remaining and len(orbit) == len(group)
        remaining -= orbit
        representatives.append(p)
    return group, representatives


def five_types():
    # After fixing a frame the fifth is (1,y,z), with 0,1,y,z distinct.
    remaining = {(1, y, z) for y in range(2, Q) for z in range(2, Q) if y != z}
    classes = {}
    while remaining:
        p = min(remaining)
        orbit = {other[0] for _, other in frame_images((*FRAME, p))}
        assert p in orbit and orbit <= remaining
        classes[p] = len(orbit)
        remaining -= orbit
    six = (*INFINITY, *map(homogeneous, (*PENTAD, FIXED)))
    deletions = {
        min(other[0] for _, other in frame_images(six[:i] + six[i + 1 :]))
        for i in range(len(six))
    }
    assert len(deletions) == 1 and sum(classes.values()) == 702
    return classes, deletions.pop()
