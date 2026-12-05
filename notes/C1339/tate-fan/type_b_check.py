"""Exhaust the period-six type-B faces up to simultaneous signed permutations."""

from itertools import combinations, product
import json


AXES = tuple(range(5))
PERIOD = 6
STEPS = tuple(range(6))
FORM_KEYS = [(axis,) for axis in AXES] + [
    (first, second, sign)
    for first, second in combinations(AXES, 2) for sign in (-1, 1)
]


def six_node_planes():
    coordinate = [tuple((axis,) for axis in axes) for axes in combinations(AXES, 3)]
    diagonal = []
    for free_axis in AXES:
        anchor, *others = (axis for axis in AXES if axis != free_axis)
        for signs in product((-1, 1), repeat=len(others)):
            diagonal.append(tuple(
                (anchor, axis, sign) for axis, sign in zip(others, signs, strict=True)
            ))
    return {"coordinate": coordinate, "diagonal": diagonal}


def value(vertex, form):
    if len(form) == 1:
        return vertex[form[0]]
    first, second, sign = form
    return vertex[first] + sign * vertex[second]


def period_walls_on_face(wall_values, face):
    active = {}
    for form, function in wall_values.items():
        values = [function[step] for step in face]
        lo, hi = min(values), max(values)
        if lo == hi:
            if lo % PERIOD == 0:
                active[form] = lo
        else:
            next_period = (lo // PERIOD + 1) * PERIOD
            assert next_period >= hi, (form, face, values)
    return active


def face_orbit_key(vertices):
    """In a fixed orientation, record each coordinate's change and first value."""
    def oriented_key(chain):
        signatures = []
        for axis in AXES:
            start = chain[0][axis]
            change = chain[-1][axis] - start
            if change == 0:
                signatures.append((0, min(start % PERIOD, -start % PERIOD)))
            else:
                step = next(i for i, vertex in enumerate(chain) if vertex[axis] != start)
                signatures.append((step, (change * start) % PERIOD))
        return tuple(sorted(signatures))

    return min(oriented_key(vertices), oriented_key(vertices[::-1]))


def main():
    planes = six_node_planes()
    faces_by_dim = [list(combinations(STEPS, dim + 1)) for dim in STEPS]
    counts = [
        dict(center_face_instances=0, coordinate_plane_incidence=0, diagonal_plane_incidence=0)
        for _ in STEPS
    ]
    orbits = [{} for _ in STEPS]
    for center in product((0, 2, 4), repeat=len(AXES)):
        simplex = [tuple(center[axis] + int(axis < step) for axis in AXES) for step in STEPS]
        wall_values = {form: [value(vertex, form) for vertex in simplex] for form in FORM_KEYS}
        for dim, faces in enumerate(faces_by_dim):
            for face in faces:
                vertices = [simplex[step] for step in face]
                active = period_walls_on_face(wall_values, face)
                status = []
                for family, family_planes in planes.items():
                    matches = 0
                    for plane in family_planes:
                        if all(form in active for form in plane):
                            assert dim <= 2, (center, face, plane)
                            # The shared lifted offsets are multiples of six, and
                            # every vertex has those exact integer values.
                            assert all(value(vertex, form) == active[form]
                                       for vertex in vertices for form in plane)
                            matches += 1
                    counts[dim][f"{family}_plane_incidence"] += matches
                    status.append(bool(matches))
                counts[dim]["center_face_instances"] += 1
                key = face_orbit_key(vertices)
                assert orbits[dim].setdefault(key, status) == status

    for count, orbit in zip(counts, orbits, strict=True):
        count["face_orbits"] = len(orbit)
        count["face_orbits_in_coordinate_planes"] = sum(a for a, _ in orbit.values())
        count["face_orbits_in_diagonal_planes"] = sum(b for _, b in orbit.values())
        count["face_orbits_in_either_family"] = sum(a or b for a, b in orbit.values())
    center_count = 3 ** len(AXES)
    face_count = sum(map(len, faces_by_dim))
    print(json.dumps({
        "period": PERIOD,
        "even_centers": center_count,
        "faces_per_simplex": face_count,
        "coordinate_planes": len(planes["coordinate"]),
        "diagonal_planes": len(planes["diagonal"]),
        "wall_relative_interior_test_count": center_count * face_count * len(FORM_KEYS),
        "plane_face_test_count": center_count * face_count * sum(map(len, planes.values())),
        "counts_by_face_dimension": counts,
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
