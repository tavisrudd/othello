#!/usr/bin/env python3
"""Construct characteristic-eleven Macaulay matrices and determinant minors."""

import importlib.util
import itertools
import json
import os
from pathlib import Path
import random
import subprocess
import sys

from flint import nmod_mat, nmod_poly

HERE = Path(__file__).resolve().parent
PRIME = 11
ROWS = 350
COLUMNS = 210
PIVOT = 3


def load_geometry():
    """Use the sibling verification bundle, with an override for relocation."""
    override = os.environ.get("PENCIL_GEOMETRY")
    sibling = HERE.parent / "geometry" / "eleven_singular.py"
    source = Path(override) if override else sibling
    spec = importlib.util.spec_from_file_location("geometry", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


geometry = load_geometry()


def matrices():
    """Return matrices for the partial derivatives of p3 and g3."""
    def act(a, b, c, d, x):
        if x == 5:
            return 5 if c == 0 else a * pow(c, -1, 5) % 5
        denominator = (c * x + d) % 5
        if denominator == 0:
            return 5
        return (a * x + b) * pow(denominator, -1, 5) % 5

    triples = sorted({
        tuple(sorted(act(a, b, c, d, x) for x in (5, 0, 1)))
        for a, b, c, d in itertools.product(range(5), repeat=4)
        if (a * d - b * c) % 5 == 1
    })
    assert len(triples) == 10
    units = [tuple(int(i == j) for i in range(5)) for j in range(5)]
    coordinates = {p: {units[i]: 1} for i, p in enumerate((5, 0, 1, 2, 3))}
    coordinates[4] = {e: PRIME - 1 for e in units}
    one = {(0,) * 5: 1}
    cubics = [{}, {}]
    for point in (5, 0, 1, 2, 3, 4):
        square = geometry.multiply(coordinates[point], coordinates[point])
        cube = geometry.multiply(square, coordinates[point])
        for exponent, coefficient in cube.items():
            cubics[0][exponent] = (cubics[0].get(exponent, 0) + coefficient) % PRIME
    for triple in triples:
        product = one
        for point in triple:
            product = geometry.multiply(product, coordinates[point])
        for exponent, coefficient in product.items():
            cubics[1][exponent] = (cubics[1].get(exponent, 0) + coefficient) % PRIME

    columns = list(geometry.monomials(6))
    indices = {exponent: i for i, exponent in enumerate(columns)}
    result = []
    for cubic in cubics:
        rows = []
        for variable in range(5):
            derivative = {}
            for exponent, coefficient in cubic.items():
                if exponent[variable]:
                    reduced = list(exponent)
                    reduced[variable] -= 1
                    reduced = tuple(reduced)
                    derivative[reduced] = (
                        derivative.get(reduced, 0) + exponent[variable] * coefficient
                    ) % PRIME
            for multiplier in geometry.monomials(4):
                row = [0] * COLUMNS
                for exponent, coefficient in derivative.items():
                    row[indices[geometry.add(exponent, multiplier)]] = coefficient
                rows.append(row)
        assert len(rows) == ROWS and len(columns) == COLUMNS
        result.append(rows)
    return result


def mat(rows):
    return nmod_mat(rows, PRIME)


def combine(left, right, parameter):
    return [
        [(a + parameter * b) % PRIME for a, b in zip(left_row, right_row)]
        for left_row, right_row in zip(left, right)
    ]


def select_rows(rows, order):
    # Pivots of the transposed matrix identify linearly independent rows.
    reduced, rank = mat([rows[i] for i in order]).transpose().rref()
    selected = []
    for i in range(rank):
        pivot = next(j for j in range(reduced.ncols()) if reduced[i, j])
        selected.append(order[pivot])
    return selected


def coefficients(polynomial):
    return [int(polynomial[i]) for i in range(polynomial.degree() + 1)]


def native_rank(driver, left, right):
    for label, rows in (
        ("t=3", combine(left, right, 3)),
        ("t=1", combine(left, right, 1)),
        ("infinity", right),
        ("t=5", combine(left, right, 5)),
    ):
        payload = " ".join(map(str, itertools.chain.from_iterable(rows)))
        output = subprocess.check_output([driver], input=payload.encode()).decode().strip()
        print(label, output, flush=True)


def generate(left, right):
    # With x=t-3, det(A+xB)=det(A)*det(I+x A^-1 B).
    pivot = combine(left, right, PIVOT)
    rng = random.Random(20261205)
    gcd = None
    minors = []
    for index in range(42):
        order = list(range(ROWS))
        rng.shuffle(order)
        ids = select_rows(pivot, order)
        if len(ids) != COLUMNS:
            raise RuntimeError(f"pivot rank {len(ids)}")
        a = mat([pivot[i] for i in ids])
        b = mat([right[i] for i in ids])
        determinant = int(a.det())
        assert determinant
        characteristic = (a.inv() * b).charpoly()
        polynomial = nmod_poly([
            int(characteristic[COLUMNS - i]) * (-1) ** i
            for i in range(COLUMNS + 1)
        ], PRIME) * determinant
        gcd = polynomial if gcd is None else gcd.gcd(polynomial)
        minors.append({"rows": ids, "det_at_pivot": determinant,
                       "polynomial": coefficients(polynomial)})
        print(f"minor {index + 1}: degree {polynomial.degree()}, gcd {gcd.degree()}")
    summary = {
        "coordinate": "x=t-3", "field": PRIME, "gcd": coefficients(gcd),
        "infinity_rank": int(mat(right).rank()), "pivot_t": PIVOT,
    }
    # Keep each witness on its own line so a changed minor has a local diff.
    fields = [f"  {json.dumps(key)}: {json.dumps(value)}"
              for key, value in summary.items()]
    records = ",\n".join("    " + json.dumps(minor, sort_keys=True) for minor in minors)
    fields.append('  "minors": [\n' + records + "\n  ]")
    (HERE / "pencil-certificate.json").write_text("{\n" + ",\n".join(fields) + "\n}\n")


def main():
    left, right = matrices()
    existing, _ = geometry.matrices()
    assert combine(left, right, 5) == existing
    if len(sys.argv) == 3 and sys.argv[1] == "native":
        native_rank(sys.argv[2], left, right)
    elif len(sys.argv) == 1:
        generate(left, right)
    else:
        raise SystemExit("usage: pencil.py [native RANK_DRIVER]")


if __name__ == "__main__":
    main()
