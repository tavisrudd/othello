"""Unordered pairs of legal continuations of the regular six in PG(2,31)."""

from collections import Counter
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "C1300"))
from openings import cell, frames  # noqa: E402
from orbits import all_orbits, finite_seed, generators, legal  # noqa: E402


def generated_group(q, menu):
    root, _, _ = finite_seed(q)
    identity = tuple(menu)
    reached = {identity}
    todo = [identity]
    steps = [{p: f(p) for p in menu} for f in generators(q, root)]
    while todo:
        image = todo.pop()
        for step in steps:
            nxt = tuple(step[p] for p in image)
            if nxt not in reached:
                reached.add(nxt)
                todo.append(nxt)
    return reached


def partition():
    q = 31
    seed, groups = all_orbits(q)
    menu = sorted(legal(q, seed))
    points = {p: (*divmod(p, q), 1) for p in menu}
    actions = list(frames(q, seed))
    base, target = actions[0]
    inverse = {cell(q, base(v)): p for p, v in points.items()}
    maps = [
        {p: inverse[cell(q, action(v))] for p, v in points.items()}
        for action, image in actions
        if image == target
    ]
    # Check the frame action against the explicit three generators on every cell.
    expected = {tuple(g[p] for p in menu) for g in maps}
    reached = generated_group(q, menu)
    assert len(maps) == len(expected) == 60 and reached == expected
    representatives = {p: group[0] for group in groups for p in group}
    degree = {g[0]: len(legal(q, (*seed, g[0]))) for g in groups}
    weights = {}
    covered = set()
    for group in groups:
        a = group[0]
        for b in sorted(legal(q, (*seed, a))):
            pair = tuple(sorted((a, b)))
            if pair in covered:
                continue
            orbit = {tuple(sorted((m[a], m[b]))) for m in maps}
            assert pair in orbit and orbit.isdisjoint(covered)
            covered.update(orbit)
            weights[min(orbit)] = len(orbit)
    incidence = Counter(p for pair in covered for p in pair)
    assert all(incidence[p] == degree[representatives[p]] for p in menu)
    assert 2 * len(covered) == sum(len(g) * degree[g[0]] for g in groups)
    return seed, groups, representatives, degree, dict(sorted(weights.items()))
