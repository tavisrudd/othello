"""Projective transfer and legal reply orbits for seven-point cap positions at order 31."""

from itertools import permutations

from pentad_transport import conic, frame_coordinates, legal_points, plane_points

PLANE = plane_points()
PENTAD = tuple(map(conic, (1, 2, 4, 8, 16)))
FRAME = frame_coordinates(PENTAD[:4])
INVERSE = {FRAME(p): p for p in PLANE}


def cell(p):
    x, y, z = FRAME(p)
    scale = pow(z, -1, 31)
    return 31 * (x * scale % 31) + y * scale % 31


def frames(points):
    for anchors in permutations(points, 4):
        action = frame_coordinates(anchors)
        yield action, tuple(action(p) for p in points if p not in anchors)


def geometry(sixth, seventh):
    seven = PENTAD + (tuple(sixth), tuple(seventh))
    if seven[-2] not in legal_points(PENTAD) or seven[-1] not in legal_points(
        seven[:-1]
    ):
        raise ValueError("target points do not extend the pentad legally")
    legal = legal_points(seven)
    actions = []
    pairs = set()
    for action, images in frames(seven):
        pulled = {INVERSE[p] for p in images}
        if PENTAD[-1] in pulled:
            pairs.add(tuple(sorted(pulled - {PENTAD[-1]})))
            if pulled == set(seven[4:]):
                actions.append(action)
    remaining = set(legal)
    orbits = {}
    while remaining:
        p = min(remaining)
        orbit = {INVERSE[action(p)] for action in actions}
        if not orbit <= remaining or p not in orbit:
            raise ValueError("target stabilizer does not partition the legal menu")
        remaining -= orbit
        cells = sorted(map(cell, orbit))
        orbits[cells[0]] = cells
    return sorted(map(cell, seven[2:])), sorted(pairs), dict(sorted(orbits.items()))


def fifths_from_targets(seeds):
    """Count which sixths these particular seven-point proofs cover at each fifth."""
    standard = tuple(FRAME(p) for p in PENTAD[:4])
    available = legal_points(standard)
    covered = {p: set() for p in available}
    for a, b in seeds:
        target = (*PENTAD, tuple(a), tuple(b))
        for _, images in frames(target):
            for p in images:
                covered[p].update(q for q in images if q != p)
    regular = {image[0] for _, image in frames(PENTAD)}
    winning = set()
    classes = []
    while available:
        p = min(available)
        five = (*standard, p)
        orbit = {image[0] for _, image in frames(five)}
        legal = legal_points(five)
        if not orbit <= available or not covered[p] <= legal:
            raise ValueError("invalid five-point orbit or sixth-point transfer")
        if any(len(covered[q]) != len(covered[p]) for q in orbit):
            raise ValueError("coverage differs within a five-point class")
        if covered[p] == legal:
            winning.update(orbit)
        classes.append([list(p), len(orbit), len(covered[p]), len(legal)])
        available -= orbit
    if winning != regular:
        raise ValueError("complete fifth choices differ from the regular pentads")
    return dict(classes=classes, winning_regular_completions=sorted(map(list, regular)))
