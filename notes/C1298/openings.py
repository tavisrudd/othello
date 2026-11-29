"""Five-arc types and six-point targets in the standard order-29 frame."""

from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "C1297"))
from geometry import (
    FIXED,
    FRAME,
    INFINITY,
    PENTAD,
    Q,
    frame_images,
    frame_map,
    homogeneous,
    legal,
)


def cell(point):
    x, y, z = point
    k = pow(z, -1, Q)
    return Q * (x * k % Q) + y * k % Q


def five_classes():
    """Map every legal fifth of the frame to its unmarked projective type."""
    table = {}
    for p in sorted(legal((0, Q + 1))):
        if p in table:
            continue
        arc = (*FRAME, homogeneous(p))
        orbit = {other[0] for _, other in frame_images(arc)}
        label = min(orbit)
        for other in orbit:
            k = cell(other)
            assert k not in table
            table[k] = label
    assert set(table) == legal((0, Q + 1)) and len(table) == 702
    return table


def deletions(seed, table):
    arc = (*INFINITY, *map(homogeneous, seed))
    result = []
    for five in combinations(arc, 5):
        slot = cell(frame_map(five[:4])(five[4]))
        result.append(table[slot])
    return result


def frame_responses(seed):
    """All ways of playing into this target from each four-frame completion."""
    arc = (*INFINITY, *map(homogeneous, seed))
    responses = set()
    for _, other in frame_images(arc):
        u, v = map(cell, other)
        responses.update(((u, v), (v, u)))
    return responses


def seventh_orbits(seed):
    arc = (*INFINITY, *map(homogeneous, seed))
    base = frame_map(arc[:4])
    rest = tuple(sorted(base(p) for p in arc[4:]))
    menu = sorted(legal(seed))
    inverse = {base(homogeneous(p)): p for p in menu}
    group = [
        {p: inverse[f(homogeneous(p))] for p in menu}
        for f, other in frame_images(arc)
        if other == rest
    ]
    todo = set(menu)
    transports = {}
    while todo:
        a = min(todo)
        images = {}
        for g in group:
            images.setdefault(g[a], g)
        assert images.keys() <= todo and a in images
        transports[a] = images
        todo.difference_update(images)
    return transports


def golden_responses(witnesses):
    """Translate the frame witnesses to the golden-ratio chart of the regular pentad."""
    arc = (*INFINITY, *map(homogeneous, PENTAD))
    to_frame = frame_map(arc[:4])
    p = cell(to_frame(arc[4]))
    moves = sorted(
        r for r in legal(PENTAD) if cell(to_frame(homogeneous(r))) in witnesses[p]
    )
    assert len(moves) == 10 and FIXED not in moves
    return moves
