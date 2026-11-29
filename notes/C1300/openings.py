"""Projective coverage for delaying openings in the two prime fields."""

from functools import lru_cache
from itertools import permutations
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
for target in ("C1297", "C80", "C1299"):
    sys.path.insert(0, str(HERE.parent / target))
from geometry import frame_map  # noqa: E402
from pentad_transport import frame_coordinates  # noqa: E402
from orbits import finite_seed, legal  # noqa: E402

INF = ((1, 0, 0), (0, 1, 0))


def cell(q, point):
    x, y, z = point
    k = pow(z, -1, q)
    return q * (x * k % q) + y * k % q


def frames(q, seed):
    arc = (*INF, *((*divmod(p, q), 1) for p in seed))
    make = frame_coordinates if q == 31 else frame_map
    for anchors in permutations(arc, 4):
        action = make(anchors)
        yield action, tuple(sorted(cell(q, action(p)) for p in arc if p not in anchors))


def orbits(q, seed):
    menu = sorted(legal(q, seed))
    actions = list(frames(q, seed))
    identity, reference = actions[0]
    inverse = {cell(q, identity((*divmod(p, q), 1))): p for p in menu}
    group = [f for f, other in actions if other == reference]
    remaining = set(menu)
    result = {}
    for p in menu:
        if p not in remaining:
            continue
        orbit = {inverse[cell(q, f((*divmod(p, q), 1)))] for f in group}
        assert p in orbit and orbit <= remaining
        remaining -= orbit
        result[p] = len(orbit)
    assert not remaining
    return result


@lru_cache(None)
def fifth_classes():
    result = {}
    for p in sorted(legal(31, (0, 32))):
        if p in result:
            continue
        orbit = {v[0] for _, v in frames(31, (0, 32, p))}
        assert not result.keys() & orbit
        result.update({k: min(orbit) for k in orbit})
    return result


def sixth_coverage(seed):
    table = fifth_classes()
    pairs = {pair for _, pair in frames(31, seed)}
    pairs |= {(b, a) for a, b in pairs}
    return {table[p] for p, _ in pairs}, {p for p, _ in pairs}


def conic_sixes():
    # Complete the conic xy=1 through the two chosen points at infinity.
    # Normalize three parameters to infinity, zero and one. Six unordered
    # points on a conic are equivalent iff a parameter projectivity takes
    # one set to the other.
    from itertools import combinations

    q = 31

    def normalize_six(params):
        ids = set()
        for a, b, c in permutations(params, 3):
            xs = tuple((1, 0) if k == q else (k, 1) for k in (a, b, c))

            def bracket(v, w):
                return v[0] * w[1] - v[1] * w[0]

            u, v, w = xs
            f = bracket(w, u) * pow(bracket(w, v) % q, -1, q) % q
            image = []
            for t in params:
                if t in (a, b, c):
                    continue
                z = (1, 0) if t == q else (t, 1)
                image.append(bracket(z, v) * f * pow(bracket(z, u) % q, -1, q) % q)
            ids.add(tuple(sorted(image)))
        return ids

    seen = set()
    candidates = []
    for other in combinations(range(2, q), 3):
        if other in seen:
            continue
        seen.update(normalize_six((q, 0, 1, *other)))
        seed = tuple(t * q + pow(t, -1, q) for t in (1, *other))
        classes, _ = sixth_coverage(seed)
        candidates.append((seed, classes, len(orbits(q, seed))))
    _, b, e = finite_seed(q)
    seed = (*b, e)
    candidates.append((seed, sixth_coverage(seed)[0], len(orbits(q, seed))))
    # Minimum number of seventh-move orbit representatives covering all fifths.
    types = sorted(set(fifth_classes().values()))
    best = {0: (0, ())}
    for seed, classes, cost in candidates:
        mask = sum(1 << types.index(c) for c in classes)
        for covered, (total, seeds) in list(best.items()):
            key = covered | mask
            option = (total + cost, seeds + (seed,))
            if key not in best or option < best[key]:
                best[key] = option
    return best[(1 << len(types)) - 1]


def roots(q, seeds=None):
    if q == 29:
        _, pentad, _ = finite_seed(q)
        return [(pentad, orbits(q, pentad))]
    if seeds is None:
        _, seeds = conic_sixes()
    assert set.union(*(sixth_coverage(s)[1] for s in seeds)) == legal(q, (0, 32))
    return [(s, orbits(q, s)) for s in seeds]
