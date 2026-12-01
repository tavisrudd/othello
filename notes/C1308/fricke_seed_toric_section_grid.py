"""Construct the exact section evaluation algebra on nine fibres of Y."""

import argparse
from collections import Counter
from hashlib import sha256
import json
from math import gcd, lcm
from pathlib import Path

from sage.all import GF, PolynomialRing, classical_modular_polynomial
from sage.schemes.elliptic_curves.ell_finite_field import supersingular_j_polynomial


HERE = Path(__file__).resolve().parent
Q = 349
FIBRE_DEGREE = 48 * 47
GRID_SIZE = 9


def pair_closed_points(endpoint_degrees, extension_degree):
    """Count closed ordered pairs from cycles of Frobenius on endpoints."""
    lengths = [
        length // gcd(length, extension_degree)
        for length in endpoint_degrees
        for _ in range(gcd(length, extension_degree))
    ]
    counts = Counter()
    for i, left in enumerate(lengths):
        for j, right in enumerate(lengths):
            if i == j:
                counts[left] += left - 1
            else:
                counts[lcm(left, right)] += gcd(left, right)
    return dict(sorted(counts.items()))


def enumerate_pair_closed_points(endpoint_degrees, extension_degree):
    """Enumerate the ordered-pair orbits directly to check the cycle formula."""
    permutation = []
    for length in endpoint_degrees:
        start = len(permutation)
        permutation.extend(start + (i + extension_degree) % length for i in range(length))
    pairs = {(i, j) for i in range(48) for j in range(48) if i != j}
    counts = Counter()
    while pairs:
        first = pairs.pop()
        i, j = first
        length = 1
        i, j = permutation[i], permutation[j]
        while (i, j) != first:
            pairs.remove((i, j))
            length += 1
            i, j = permutation[i], permutation[j]
        counts[length] += 1
    return dict(sorted(counts.items()))


def canonical_square_root(value):
    root = value.sqrt()
    return min((root, -root), key=lambda element: tuple(map(int, element.polynomial().list())))


def fibre_algebra(f, dyadic_square, field):
    """Return the rank-2256 algebra and its coordinates s, p, v."""
    endpoint_ring = PolynomialRing(field, "Z")
    f = endpoint_ring(f)
    left_ring = endpoint_ring.quotient(f, "z")
    z = left_ring.gen()
    right_ring = PolynomialRing(left_ring, "W")
    W = right_ring.gen()
    divided_difference, remainder = right_ring(f.list()).quo_rem(W - z)
    assert remainder == 0 and divided_difference.is_monic()
    assert divided_difference.degree() == 47
    fibre = right_ring.quotient(divided_difference, "w")
    w = fibre.gen()
    z = fibre(z)
    y = canonical_square_root(field(dyadic_square))
    return fibre, (z + w, z * w, y * (z - w))


def compute():
    base = GF(Q)
    ring = PolynomialRing(base, "T")
    T = ring.gen()
    residues = json.loads((HERE / "fricke_seed_heegner_residue.json").read_bytes())
    row, = (row for row in residues["mod_349"] if row["sqrt77_residue"] == 135)
    plus, minus = (ring(row[key]) for key in ("plus_ascending", "minus_ascending"))
    field = base.extension(plus, "a")
    cm_midpoints = plus * minus
    supersingular = ring(supersingular_j_polynomial(Q, use_cache=False))
    phi = classical_modular_polynomial(47)
    fibres = []
    rational_points = []
    for t in base:
        u = 1 - 2 * t**2
        dyadic_square = u * (t - 1)
        if not dyadic_square:
            continue
        x = u**2
        j = 64 * (4 * x - 1)**3 / x
        if cm_midpoints(j) == 0 or supersingular(j) == 0 or j in (0, 1728):
            continue
        f = ring(phi(j, T))
        assert f.degree() == 48 and f.is_monic()
        if f.gcd(f.derivative()).degree():
            continue

        fibre, (s, p, v) = fibre_algebra(f, dyadic_square, field)
        assert v**2 == fibre(dyadic_square) * (s**2 - 4 * p)
        endpoint_degrees = sorted(int(factor.degree()) for factor, _ in f.factor())
        point_counts = pair_closed_points(endpoint_degrees, field.degree())
        assert point_counts == enumerate_pair_closed_points(endpoint_degrees, field.degree())
        if dyadic_square.is_square():
            roots = sorted(map(int, f.roots(multiplicities=False)))
            if len(roots) == 2:
                z, w = map(base, roots)
                square_root = dyadic_square.sqrt()
                rational_points.extend({
                    "t": int(t),
                    "s": int(z + w),
                    "p": int(z * w),
                    "v": v_value,
                } for v_value in sorted(map(int, (square_root * (z - w), -square_root * (z - w)))))
        assert sum(degree * count for degree, count in point_counts.items()) == FIBRE_DEGREE
        coefficients = list(map(int, f.list()))
        fibres.append({
            "t": int(t),
            "midpoint_j": int(j),
            "dyadic_square": int(dyadic_square),
            "phi_ascending": coefficients,
            "endpoint_frobenius_cycle_lengths_over_F349": endpoint_degrees,
            "closed_point_count_by_degree_over_F3496": point_counts,
        })
        if len(fibres) == GRID_SIZE:
            break

    assert len({row["t"] for row in fibres}) == GRID_SIZE
    grid_degree = GRID_SIZE * FIBRE_DEGREE
    assert grid_degree > 8 * FIBRE_DEGREE
    return {
        "characteristic": Q,
        "base_field_modulus_ascending": list(map(int, plus.list())),
        "fibre_degree": FIBRE_DEGREE,
        "grid_degree": grid_degree,
        "injective_evaluation_through_multiple_of_infinity_fibre": 8,
        "fibres": fibres,
        "grid_points_rational_over_F349": rational_points,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    certificate = (json.dumps(compute(), indent=2) + "\n").encode()
    path = HERE / "fricke_seed_toric_section_grid.json"
    if args.check:
        assert certificate == path.read_bytes()
    else:
        path.write_bytes(certificate)
    print(f"{path.name} {sha256(certificate).hexdigest()}")


if __name__ == "__main__":
    main()
