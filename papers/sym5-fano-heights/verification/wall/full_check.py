#!/usr/bin/env python3
"""Check the exact one-marking anchor table and independently replay selected anchors."""

import argparse
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations, product
from math import gcd
from pathlib import Path
import subprocess

DIM = 5
PERIOD = 6
IDENTITY = tuple(range(DIM))
PERMUTATIONS = tuple(permutations(IDENTITY))
TAU = ((1, 0, 3, 2, 4), 0)
GROUP = tuple((perm, signs) for perm in PERMUTATIONS for signs in range(32))
FAMILIES = ("ZZ", "ZW", "WW")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def parity(perm):
    return sum(perm[i] > perm[j] for i, j in combinations(IDENTITY, 2)) % 2


def character(action):
    perm, signs = action
    return (-1) ** (parity(perm) + signs.bit_count())


def multiply(left, right):
    perm, signs = left
    other, more_signs = right
    return tuple(other[i] for i in perm), signs ^ permute_mask(more_signs, perm)


def permute_mask(mask, perm):
    return sum(((mask >> j) & 1) << i for i, j in enumerate(perm))


def inverse(action):
    perm, signs = action
    inv = tuple(perm.index(i) for i in IDENTITY)
    return inv, permute_mask(signs, inv)


def orbit(action, family, stabilizer=(TAU,)):
    orbit_set = {action}
    frontier = [action]
    while frontier:
        member = frontier.pop()
        neighbors = [
            candidate
            for symmetry in stabilizer
            for candidate in (multiply(symmetry, member), multiply(member, symmetry))
        ]
        if family != "ZW":
            neighbors.append(inverse(member))
        for candidate in neighbors:
            if candidate not in orbit_set:
                frontier.append(candidate)
                orbit_set.add(candidate)
    return orbit_set


def transform(vector, action):
    perm, signs = action
    return tuple((-1 if signs >> i & 1 else 1) * vector[j] for i, j in enumerate(perm))


def squares(path):
    source = Path(__file__).resolve().parent
    if path is None:
        vertex_lines = subprocess.check_output(
            ["awk", "-f", source / "squares.awk", source / "certificate.txt"], text=True
        ).splitlines()
    else:
        vertex_lines = path.read_text().splitlines()
    w = []
    for line in vertex_lines:
        vertices = tuple(map(int, line.split()))
        require(len(vertices) == 20 and set(vertices) <= {0, 2, 4}, "invalid vertices")
        origin, x, opposite, y = (vertices[i:i + 5] for i in range(0, 20, 5))
        a, b = (tuple((v - o + 3) % 6 - 3 for v, o in zip(end, origin)) for end in (x, y))
        require(
            tuple((o + u + v) % 6 for o, u, v in zip(origin, a, b)) == opposite,
            "inconsistent opposite vertex",
        )
        for axis in (a, b):
            nonzero = [v for v in axis if v]
            require(len(nonzero) == 3 and len(set(nonzero)) == 1, "invalid W axis")
        w.append((origin, a, b))
    require(len(w) == 45, "expected 45 W squares")
    directions = [tuple(6 * (i == j) for i in IDENTITY) for j in IDENTITY] + [(-6,) * 5]
    z = [((0,) * 5, a, b) for a, b in combinations(directions, 2)]
    return {"Z": z, "W": w}


def canonical_square(square):
    origin, *axes = square
    axes = tuple(axes)
    negative = [axis for axis in axes if next(v for v in axis if v) < 0]
    low = tuple((x + sum(axis[i] for axis in negative)) % PERIOD for i, x in enumerate(origin))
    positive = tuple(sorted(tuple(-v for v in axis) if axis in negative else axis for axis in axes))
    return low, positive


def w_stabilizer(source):
    expected = Counter(map(canonical_square, source))
    stabilizer = []
    for action in GROUP:
        if action[1] not in (0, 31):
            # A mixed sign change breaks at least one three-subset indicator.
            continue
        actual = Counter(canonical_square(tuple(transform(v, action) for v in box)) for box in source)
        if actual == expected:
            require(character(action) == 1, "odd element in W stabilizer")
            stabilizer.append(action)
    require(len(stabilizer) == 8, "unexpected W stabilizer size")
    return tuple(stabilizer)


def determinant(rows):
    # Fraction-free elimination with row pivoting.
    size = len(rows)
    matrix = [list(row) for row in rows]
    divisor = sign = 1
    for k in range(size - 1):
        pivot = next((i for i in range(k, size) if matrix[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            matrix[k], matrix[pivot] = matrix[pivot], matrix[k]
            sign = -sign
        diagonal = matrix[k][k]
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                matrix[i][j] = (diagonal * matrix[i][j] - matrix[i][k] * matrix[k][j]) // divisor
        divisor = diagonal
    return sign * matrix[-1][-1]


def minors(columns):
    rows = tuple(zip(*columns))
    return tuple(determinant(rows[:i] + rows[i + 1:]) for i in IDENTITY)


def source_boxes(source, family, action):
    for (_, a, b), (_, c, d) in product(source[family[0]], source[family[1]]):
        yield (a, b, transform(c, action), transform(d, action))


def exact_geometry(source, family, signs):
    # Both families contain every unordered pair of their axes. A coordinate permutation
    # just reorders the second family's pairs and can reverse individual axes.
    totals = [0] * DIM
    index_square = 0
    for columns in source_boxes(source, family, (IDENTITY, signs)):
        maximal = minors(columns)
        index_square += gcd(*maximal) ** 2
        for i, minor in enumerate(maximal):
            totals[i] += minor ** 2
    # The map to the four retained elliptic coordinates has degree
    # sum(minor^2)/6^4. Their abscissa maps multiply this degree by 16.
    degrees = tuple(Fraction(16 * total, PERIOD**4) for total in totals)
    return degrees, index_square


def cofactor_rows(rows):
    return tuple(
        tuple(
            (-1) ** (i + j)
            * determinant(tuple(row[:i] + row[i + 1:] for row in rows[:j] + rows[j + 1:]))
            for j in IDENTITY
        )
        for i in IDENTITY
    )


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def anchor(source, family, action, support, degrees):
    """Compute twice the valuation difference by integrating the straight-line slope jumps."""
    total = 4 * sum(d for i, d in enumerate(degrees) if support >> i & 1)
    active = [i for i in IDENTITY if support >> i & 1]
    active_mask = sum(1 << i for i in active)
    for signs in range(1 << len(active)):
        # Moving coordinate signs from the box to the path changes both its
        # direction and its infinitesimal displacement.
        active_signs = sum(((signs >> j) & 1) << i for j, i in enumerate(active))
        sheet_signs = [sheet for sheet in range(32) if sheet & active_mask == active_signs]
        ray = [0] * DIM
        for i in active:
            ray[i] = -1 if active_signs >> i & 1 else 1
        for (left, a, b), (right, c, d) in product(source[family[0]], source[family[1]]):
            shifted = transform(right, action)
            origin = tuple((u + v) % PERIOD for u, v in zip(left, shifted))
            cols = (a, b, transform(c, action), transform(d, action), tuple(-v for v in ray))
            rows = tuple(zip(*cols))
            det = determinant(rows)
            if not det:
                continue
            cofactors = cofactor_rows(rows)
            if det < 0:
                cofactors = tuple(tuple(-v for v in row) for row in cofactors)
                det = -det
            # Offset by (epsilon, epsilon^2, ..., epsilon^5). The first
            # nonzero coefficient determines the boundary side exactly.
            first = tuple(next((i, v) for i, v in enumerate(row) if v) for row in cofactors[:4])
            ranges = []
            for o, row in zip(origin, rows):
                low = o + sum(min(v, 0) for v in row[:4]) - 2 * abs(row[4])
                high = o + sum(max(v, 0) for v in row[:4]) + 2 * abs(row[4])
                ranges.append(range(-((-low) // PERIOD), (high // PERIOD) + 1))
            for lattice in product(*ranges):
                rhs = tuple(PERIOD * k - o for k, o in zip(lattice, origin))
                time = abs(dot(cofactors[4], rhs))
                if time >= 2 * det:
                    continue
                allowed = sheet_signs
                for row, (axis, coefficient) in zip(cofactors[:4], first):
                    location = dot(row, rhs)
                    if not 0 <= location <= det:
                        allowed = ()
                        break
                    if location in (0, det):
                        # At the lower endpoint the perturbation must increase the
                        # parameter. At the upper endpoint it must decrease it.
                        negative = (location == det) ^ (coefficient < 0)
                        allowed = [sheet for sheet in allowed if bool(sheet >> axis & 1) == negative]
                        if not allowed:
                            break
                total -= (2 * det - time) * len(allowed)
    return total


def load_table(path):
    result = {family: {} for family in FAMILIES}
    with path.open() as text:
        for number, line in enumerate(text, 1):
            fields = line.split()
            if fields[:1] != ["g"]:
                continue
            require(len(fields) == 42, f"incorrect row width on line {number}")
            _, family, perm, signs, chi, *values = fields
            action = tuple(map(int, perm)), int(signs)
            require(family in result and action in GROUP, f"invalid action on line {number}")
            require(action not in result[family], f"duplicate action on line {number}")
            require(int(chi) == character(action), f"incorrect character on line {number}")
            values = tuple(map(int, values))
            result[family][action] = values[:5], values[5], (0,) + values[6:]
    return result


def aggregate(rows, source):
    @cache
    def geometry(family, signs):
        return exact_geometry(source, family, min(signs, 31 ^ signs))

    stabilizer = w_stabilizer(source["W"])
    for family, expected_count in zip(FAMILIES, (568, 976, 568)):
        family_rows = rows[family]
        require(set(family_rows) == set(GROUP), f"incomplete {family} group coverage")
        elementary_covered = set()
        strong_covered = set()
        elementary_count = strong_count = 0
        sum_anchors = [0] * 6
        sum_degrees = sum_index = 0
        for action, (degrees, index_square, anchors) in family_rows.items():
            if action not in elementary_covered:
                elementary_covered.update(orbit(action, family))
                elementary_count += 1
            require(
                (degrees, index_square) == geometry(family, action[1]),
                f"{family} degree or index mismatch for {action}",
            )
            # Algebraic mixed intersection [u^2 v^2] on the four retained
            # coordinates, followed by the four abscissa maps of degree two.
            scales = {"Z": 6, "W": 2}
            common = 16 * (scales[family[0]] * scales[family[1]]) ** 2
            for omitted in IDENTITY:
                sign_sum = sum(1 - 2 * (action[1] >> j & 1)
                               for j in IDENTITY if j != omitted)
                require(degrees[omitted] == common * (30 + 2 * (16 - sign_sum**2)),
                        f"{family} Gram degree mismatch at {action}, slot {omitted}")
            chi = character(action)
            sum_degrees += chi * sum(degrees)
            sum_index += chi * index_square
            for mask, weight in enumerate(anchors):
                count = mask.bit_count()
                bound = 4 * sum(d for i, d in enumerate(degrees) if mask >> i & 1)
                require(0 <= weight <= bound,
                        f"{family} anchor bound failure for {action}, support {mask}")
                sum_anchors[count] += chi * weight
            symmetries = stabilizer if family == "WW" else (TAU,)
            for symmetry in symmetries:
                left = family_rows[multiply(symmetry, action)][2]
                right = family_rows[multiply(action, symmetry)][2]
                perm = inverse(symmetry)[0]
                require(
                    left == tuple(anchors[permute_mask(mask, perm)] for mask in range(32))
                    and right == anchors,
                    f"{family} affine-square symmetry mismatch for {action}",
                )
            if family != "ZW":
                flipped = family_rows[inverse(action)][2]
                require(
                    flipped == tuple(anchors[permute_mask(mask, action[0])] for mask in range(32)),
                    f"{family} source-swap mismatch for {action}",
                )
            if family == "WW" and action not in strong_covered:
                strong_covered.update(orbit(action, family, stabilizer))
                strong_count += 1
            if family != "WW":
                perm, signs = action
                require(
                    family_rows[perm, 31 ^ signs][2] == anchors,
                    f"{family} central-inversion mismatch for {action}",
                )
        require(elementary_count == expected_count, f"{family} orbit count mismatch")
        weighted = sum(value * 2**i for i, value in enumerate(sum_anchors))
        anchor_mean = Fraction(weighted, 2 * 3**DIM)
        # The wall sum in three-division.md runs over all 32 sign translates.
        correction = (27 * sum_degrees - Fraction((1 << DIM) * sum_index, 96)) / 3**DIM
        require((sum_degrees, sum_index) == (0, 0), f"nonzero {family} signed wall correction")
        if family != "WW":
            require(not any(sum_anchors), f"{family} signed anchors did not cancel")
        signed_v11 = (anchor_mean + correction) / 2
        rational_log_mean = -signed_v11 / 4
        height = -rational_log_mean / 7680
        print(f"{family} signed_v11_projected={signed_v11} "
              f"rational_log11_coefficient={rational_log_mean} height_log11={height}")
        print(f"{family} rows={len(family_rows)} tau_orbits={expected_count}"
              f" signed_anchor_sums={sum_anchors[1:]} signed_weighted_twice_v_s={weighted}"
              f" signed_sum_degrees={sum_degrees} signed_I2={sum_index}"
              f" signed_v_s_anchor_mean={anchor_mean} signed_v_s_wall_mean={correction}"
              f" signed_v_s_mean={anchor_mean + correction} W_double_cosets={strong_count}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", type=Path, help="Ergodis anchor table")
    parser.add_argument("--squares", type=Path, help="override the cyclic W square vertices")
    parser.add_argument(
        "--anchor", action="append", nargs=4, metavar=("FAMILY", "PERM", "SIGNS", "SUPPORT"),
        help="independently replay a listed row's anchor for an integer support mask",
    )
    arguments = parser.parse_args()
    source = squares(arguments.squares)
    rows = load_table(arguments.table)
    aggregate(rows, source)
    controls = [
        ("ZZ", "01234", "0", "1"),
        ("ZW", "01234", "0", "1"),
        ("WW", "01234", "0", "1"),
        ("WW", "01234", "0", "3"),
        ("WW", "01324", "0", "5"),
        ("WW", "10234", "1", "9"),
    ]
    for family, perm, signs, mask in controls + (arguments.anchor or []):
        action = tuple(map(int, perm)), int(signs)
        support = int(mask)
        require(1 <= support < 32, "support must be from 1 to 31")
        degrees, _, expected = rows[family][action]
        actual = anchor(source, family, action, support, degrees)
        require(actual == expected[support], f"anchor mismatch: {actual} != {expected[support]}")
        print(f"{family} {perm} {signs} support={support} twice_v_s={actual}")


if __name__ == "__main__":
    main()
