"""Check exact witnesses for the grid and signed Tate decompositions."""

from fractions import Fraction
from itertools import combinations, permutations, product
import json
from math import gcd, prod


AXES = tuple(range(5))


def indicator(support):
    return tuple(int(axis in support) for axis in AXES)


def dot(left, right):
    return sum(a * b for a, b in zip(left, right, strict=True))


def form(coefficients):
    return tuple(coefficients.get(axis, 0) for axis in AXES)


def signed_normals():
    for size in (1, 2, 3):
        for support in combinations(AXES, size):
            for signs in product((-1, 1), repeat=size - 1):
                yield form(dict(zip(support, (1, *signs), strict=True)))


def check_grid():
    left, right = indicator((0, 1, 2)), indicator((0, 3, 4))
    a, b = Fraction(1, 3), Fraction(1, 6)
    point = tuple(a * u + b * v for u, v in zip(left, right, strict=True))
    face_vertices = ((0, 0, 0, 0, 0), left, (1, 1, 1, 1, 1), (1, 0, 0, 0, 0))
    face_weights = (1 - point[0], a - b, b, b)
    assert all(weight > 0 for weight in face_weights) and sum(face_weights) == 1
    assert point == tuple(dot(face_weights, coord) for coord in zip(*face_vertices, strict=True))

    covector = (1, -1, 0, -1, 0)
    assert dot(covector, left) == dot(covector, right) == 0
    crosses = [(point[0] + step, *point[1:]) for step in (Fraction(-1, 12), Fraction(1, 12))]
    assert all(1 > x[0] > x[1] == x[2] > x[3] == x[4] > 0 for x in crosses)
    return {
        "point": list(map(str, point)),
        "face_barycentric_coordinates": list(map(str, face_weights)),
        "covector_values_inside_face": [str(dot(covector, x)) for x in crosses],
    }


def check_square(left, right, left_parameter, right_parameter, normals):
    assert (dot(left_parameter, left), dot(left_parameter, right)) == (1, 0)
    assert (dot(right_parameter, left), dot(right_parameter, right)) == (0, 1)

    # Each relation sets one coordinate equal to its prescribed linear
    # combination of the two recovered parameters.
    relations = [
        tuple(int(i == j) - left[i] * left_parameter[j] - right[i] * right_parameter[j]
              for j in AXES)
        for i in AXES
    ]
    for covector in (*relations, left_parameter, right_parameter):
        if any(covector):
            assert covector in normals or tuple(-entry for entry in covector) in normals
    assert sum(any(covector) for covector in relations) == 3


def check_square_family(normals):
    coordinate = [indicator((axis,)) for axis in AXES]
    counts = {"axial_axial": 0, "axial_diagonal": 0, "triple_triple": 0}
    for i, j in combinations(AXES, 2):
        check_square(coordinate[i], coordinate[j], coordinate[i], coordinate[j], normals)
        counts["axial_axial"] += 1
    for i in AXES:
        j = next(axis for axis in AXES if axis != i)
        axial_parameter = tuple(int(axis == i) - int(axis == j) for axis in AXES)
        check_square(coordinate[i], (1, 1, 1, 1, 1), axial_parameter, coordinate[j], normals)
        counts["axial_diagonal"] += 1
    for left, right in combinations(map(set, combinations(AXES, 3)), 2):
        i, j = min(left - right), min(right - left)
        check_square(indicator(left), indicator(right), coordinate[i], coordinate[j], normals)
        counts["triple_triple"] += 1
    return counts


def sign(permutation):
    return (-1) ** sum(a > b for a, b in combinations(permutation, 2))


def determinant(rows):
    return sum(sign(perm) * prod(rows[i][j] for i, j in enumerate(perm))
               for perm in permutations(AXES))


def check_chamber(normals):
    vertex = (Fraction(1, 2),) * 5
    active = {normal for normal in normals if dot(normal, vertex).denominator == 1}
    difference_and_sum = {
        form({i: 1, j: second})
        for i, j in combinations(AXES, 2) for second in (-1, 1)
    }
    assert active == difference_and_sum
    witness = (5, 4, 3, 2, 1)
    assert all(dot(normal, witness) > 0 for normal in active)

    facets = (
        (1, -1, 0, 0, 0),
        (0, 1, -1, 0, 0),
        (0, 0, 1, -1, 0),
        (0, 0, 0, 1, -1),
        (0, 0, 0, 1, 1),
    )
    rays = (
        (1, 0, 0, 0, 0),
        (1, 1, 0, 0, 0),
        (1, 1, 1, 0, 0),
        (1, 1, 1, 1, -1),
        (1, 1, 1, 1, 1),
    )
    assert all(facet in active for facet in facets)
    assert all(gcd(*ray) == 1 for ray in rays)
    diagonal = (1, 1, 1, 2, 2)
    pairings = tuple(tuple(dot(facet, ray) for ray in rays) for facet in facets)
    assert pairings == tuple(tuple(diagonal[i] if i == j else 0 for j in AXES) for i in AXES)
    assert all(dot(normal, ray) >= 0 for normal in active for ray in rays)
    ray_determinant = determinant(rays)
    assert ray_determinant == 2
    return {
        "vertex": list(map(str, vertex)),
        "normal_classes": len(normals),
        "active_normal_classes": len(active),
        "facet_ray_pairings_diagonal": diagonal,
        "primitive_rays": rays,
        "primitive_ray_determinant": ray_determinant,
    }


def main():
    normals = set(signed_normals())
    certificate = {
        "grid": check_grid(),
        "signed_arrangement_square_templates": check_square_family(normals),
        "signed_arrangement_chamber": check_chamber(normals),
    }
    print(json.dumps(certificate, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
