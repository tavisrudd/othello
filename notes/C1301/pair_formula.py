"""Certify the flag incidences over Z[t]/(t^2-t-1) and check the finite-field counts."""

from collections import Counter
from itertools import combinations
import json

from pairs import HERE, all_orbits, finite_seed

ZERO = (0, 0)
ONE = (1, 0)
SIX = (
    (ONE, ZERO, ZERO),
    (ZERO, ONE, ZERO),
    (ONE, ONE, ONE),
    ((0, 1), (-1, 1), ONE),
    ((1, 1), (2, -1), ONE),
    ((2, 0), (4, -2), ONE),
)


def multiply(u, v):
    a, b = u
    c, d = v
    return a * c + b * d, a * d + b * c + b * d


def cross(u, v):
    coords = []
    for i, j in ((1, 2), (2, 0), (0, 1)):
        a, b = multiply(u[i], v[j])
        c, d = multiply(u[j], v[i])
        coords.append((a - c, b - d))
    return tuple(coords)


def dot(u, v):
    return tuple(map(sum, zip(*(multiply(a, b) for a, b in zip(u, v, strict=True)))))


def norm(u):
    a, b = u
    return abs(a * a + a * b - b * b)


def audit_flags():
    chords = {(i, j): cross(SIX[i], SIX[j]) for i, j in combinations(range(6), 2)}
    assert Counter(
        norm(dot(chords[i, j], SIX[k])) for i, j, k in combinations(range(6), 3)
    ) == {1: 20}
    intersections = {}
    for i, j in combinations(chords, 2):
        if set(i).isdisjoint(j):
            point = cross(chords[i], chords[j])
            incident = tuple(
                k for k, chord in chords.items() if dot(chord, point) == ZERO
            )
            intersections[incident] = point
    assert Counter(map(len, intersections)) == {2: 15, 3: 10}
    nonincidences = Counter(
        norm(dot(chord, point))
        for keys, point in intersections.items()
        for key, chord in chords.items()
        if key not in keys
    )
    assert nonincidences == {1: 300, 4: 15}
    doubles = {keys: point for keys, point in intersections.items() if len(keys) == 2}
    flags = []
    other_double = Counter()
    for keys, point in doubles.items():
        fixed = sorted(set(range(6)).difference(*keys))
        axis = chords[tuple(fixed)]
        center_scale = dot(axis, point)
        # Reflection with center D and axis L acts as 2 D L(v) - L(D) v.
        for i, j in keys:
            incidence = dot(axis, SIX[i])
            image = []
            for coord, entry in zip(point, SIX[i], strict=True):
                a, b = multiply(incidence, coord)
                c, d = multiply(center_scale, entry)
                image.append((2 * a - c, 2 * b - d))
            assert cross(image, SIX[j]) == (ZERO, ZERO, ZERO)
        for s in fixed:
            flag = cross(SIX[s], point)
            flags.append(flag)
            for other, other_point in doubles.items():
                if other != keys:
                    other_double[norm(dot(flag, other_point))] += 1
    assert len(flags) == 30 and other_double == {1: 240, 4: 60, 5: 120}
    return flags


def main():
    flags = audit_flags()
    for row in json.loads((HERE / "pair-counts.json").read_text()):
        q = row["q"]
        if q == 31:
            direct = json.loads((HERE / "pairs-31.json").read_text())
            assert all(row[k] == direct[k] for k in ("unordered_pairs", "pair_orbits"))
        root, _, _ = finite_seed(q)
        _, groups = all_orbits(q)
        lines = [tuple((a + b * root) % q for a, b in line) for line in flags]
        base = q * q - 20 * q + 110
        for group, degree in zip(groups, row["eighths_per_seventh"], strict=True):
            for p in group:
                x, y = divmod(p, q)
                on = sum((a * x + b * y + c) % q == 0 for a, b, c in lines)
                assert degree == base - on
        assert 2 * row["unordered_pairs"] == (q - 5) * (q - 9) * base - 30 * (q - 9)
    print(
        "All 30 flags retain their ten blocked points in characteristic greater than five."
    )
    print(
        "The incidence formula agrees with every seventh in the seven prime-field controls."
    )


if __name__ == "__main__":
    main()
