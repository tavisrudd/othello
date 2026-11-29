"""Projectively transport checked seven-point witnesses back to the regular pentad."""

from itertools import combinations, permutations

Q = 31


def normalize(v):
    scale = pow(next(z for z in v if z % Q), -1, Q)
    return tuple(x * scale % Q for x in v)


def conic(t):
    return (1, 0, 0) if t is None else normalize((t * t, 1, t))


def cross(a, b):
    return (
        (a[1] * b[2] - a[2] * b[1]) % Q,
        (a[2] * b[0] - a[0] * b[2]) % Q,
        (a[0] * b[1] - a[1] * b[0]) % Q,
    )


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True)) % Q


def frame_coordinates(frame):
    """Send four ordered arc points to the three axes and (1,1,1)."""
    a, b, c, d = frame
    lines = (cross(b, c), cross(c, a), cross(a, b))
    rows = [tuple(z * pow(dot(row, d), -1, Q) % Q for z in row) for row in lines]
    return lambda p: normalize(tuple(dot(row, p) for row in rows))


def plane_points():
    return (
        [(1, y, z) for y in range(Q) for z in range(Q)]
        + [(0, 1, z) for z in range(Q)]
        + [(0, 0, 1)]
    )


def legal_points(seed):
    secants = [cross(a, b) for a, b in combinations(seed, 2)]
    return {p for p in plane_points() if all(dot(line, p) for line in secants)}


def affine_image(matrix, p):
    """Lift a parameter projectivity to the conic plane and dehomogenize."""
    a, b, c, d = matrix
    x, y, z = p
    X = a * a * x + b * b * y + 2 * a * b * z
    Y = c * c * x + d * d * y + 2 * c * d * z
    Z = a * c * x + b * d * y + (a * d + b * c) * z
    scale = pow(Z, -1, Q)
    return X * scale % Q, Y * scale % Q


def audit(extra_parameters):
    B = tuple(map(conic, (1, 2, 4, 8, 16)))
    curve = {conic(t) for t in [None, *range(Q)]}
    plane = plane_points()
    legal = legal_points(B)
    frame = frame_coordinates(B[:4])
    inverse = {frame(p): p for p in plane}
    assert len(inverse) == len(plane)

    def pulls(target):
        for anchors in permutations(target, 4):
            action = frame_coordinates(anchors)
            rest = {inverse[action(p)] for p in target if p not in anchors}
            if B[4] in rest:
                yield anchors, rest - {B[4]}

    # Every automorphism has one image of the ordered first four. Conversely
    # an image frame admitting the fifth point gives a unique automorphism.
    group = [frame_coordinates(anchors) for anchors, _ in pulls(B)]
    targets = {
        "two_fixed_conic": B + (conic(None), conic(0)),
        "fixed_exterior": B + (conic(None), (0, 0, 1)),
        "common_seven": B + tuple(map(conic, extra_parameters)),
    }
    used = set()
    table = {}
    for label, seven in targets.items():
        edges = set()
        for _, pair in pulls(seven):
            assert len(pair) == 2 and pair <= legal
            edges.add(tuple(sorted(pair)))
        points = {p for pair in edges for p in pair}
        table[label] = dict(
            pairs=len(edges),
            on_conic=len(points & curve),
            off_conic=len(points - curve),
        )
        used |= points

    def orbits(domain):
        remaining = set(domain)
        reps = []
        while remaining:
            p = min(remaining)
            orbit = {inverse[g(p)] for g in group}
            assert orbit <= remaining
            reps.append([len(orbit), *p])
            remaining -= orbit
        return sorted(reps)

    return dict(
        stabilizer=len(group),
        legal=len(legal),
        on_conic=len(legal & curve),
        covered=table,
        unaccounted_on_conic=len((legal & curve) - used),
        unaccounted_off_conic=len(legal - curve - used),
        off_conic_representatives_with_size=orbits(legal - curve - used),
    )
