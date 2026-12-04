#!/usr/bin/env python3
"""Replay the normalized mixed tangent rank and projection coefficients."""

import argparse
from itertools import combinations
import json
from pathlib import Path
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent
DEFAULT_LIB = (
    Path.home()
    / ".cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"
)


def difference(edge, size):
    positive, negative = edge
    return [int(i == positive) - int(i == negative) for i in range(size)]


def exterior_coefficient(rows):
    """Compute the coefficient of e_0 wedge e_1 wedge e_2 wedge e_3."""
    coefficients = {(): 1}
    for row in rows:
        extended = {}
        for indices, coefficient in coefficients.items():
            for index, value in enumerate(row):
                if index in indices:
                    continue
                key = tuple(sorted((*indices, index)))
                sign = (-1) ** sum(previous > index for previous in indices)
                extended[key] = extended.get(key, 0) + sign * coefficient * value
        coefficients = extended
    return coefficients[tuple(range(len(rows)))]


def native_ranks(matrices, prime, native_lib):
    assert prime == 23, "native driver is specialized to prime 23"
    payload = []
    for matrix in matrices:
        values = [value % prime for row in matrix for value in row]
        payload.append(" ".join(map(str, [len(matrix), len(matrix[0]), *values])))
    with tempfile.TemporaryDirectory(prefix="mixed-tangent-") as directory:
        runner = Path(directory) / "rank"
        subprocess.run(
            [
                "rustc", "--edition=2024", str(HERE / "tangent-native.rs"),
                "--extern", f"ergodis={native_lib}",
                "-L", f"dependency={native_lib.parent}", "-o", str(runner),
            ],
            check=True,
        )
        result = subprocess.run(
            [str(runner)], input="\n".join(payload) + "\n",
            text=True, check=True, capture_output=True,
        )
    return list(map(int, result.stdout.splitlines()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--native-lib", type=Path, default=DEFAULT_LIB)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    inputs = json.loads((HERE / "tangent-input.json").read_text())
    labels = inputs["coordinate_labels"]
    translation = [
        i if label == "infinity" else labels.index(str((int(label) + 1) % 5))
        for i, label in enumerate(labels)
    ]
    edges = inputs["base_edges"]
    translated = [[translation[i] for i in edge] for edge in edges]
    center = inputs["star_center"]
    columns = [difference(edge, len(labels)) for edge in edges + translated]
    tangent = [
        [column[i] - column[center] for column in columns]
        for i in range(len(labels)) if i != center
    ]
    projection = inputs["projection_labels"]
    projected_tangent = [tangent[i] for i in projection]
    star = [difference((i, center), len(labels)) for i in projection]
    gram = [
        [sum(x * y for x, y in zip(left, right, strict=True)) for right in star]
        for left in star
    ]
    scales = inputs["projection_scales"]
    row_choices = list(combinations(range(len(gram)), 2))
    cases = {}
    matrices = [tangent, projected_tangent, gram]
    for label, right_scale in (("mixed_z_w", scales["w"]), ("control_z_z", scales["z"])):
        allocations = [
            [
                [(scales["z"] if i in selected else right_scale) * value for value in row]
                for i, row in enumerate(gram)
            ]
            for selected in row_choices
        ]
        cases[label] = (right_scale, allocations)
        matrices.extend(allocations)

    # Run Ergodis on all finite-field matrices before the integer replay.
    ranks = native_ranks(matrices, inputs["prime"], args.native_lib.resolve())
    assert ranks == [4] * len(matrices), ranks
    result = {
        "normalized_tangent": tangent,
        "normalized_tangent_rank_mod_23": ranks[0],
        "projected_tangent_rank_mod_23": ranks[1],
        "projected_tangent_determinant": exterior_coefficient(projected_tangent),
        "projection_gram": gram,
        "projection_gram_rank_mod_23": ranks[2],
        "projection_gram_determinant": exterior_coefficient(gram),
        "projections": {},
    }
    assert result["projected_tangent_determinant"] == 1
    assert result["projection_gram_determinant"] == len(gram) + 1
    offset = 3
    for label, (right_scale, allocations) in cases.items():
        contributions = [exterior_coefficient(rows) for rows in allocations]
        coefficient = sum(contributions)
        closed_form = len(row_choices) * scales["z"]**2 * right_scale**2 * (len(gram) + 1)
        assert coefficient == closed_form
        result["projections"][label] = {
            "allocation_ranks_mod_23": ranks[offset : offset + len(allocations)],
            "exterior_contributions": contributions,
            "coefficient_u2_v2": coefficient,
        }
        offset += len(allocations)

    encoded = json.dumps(result, indent=2) + "\n"
    if args.check:
        assert encoded == (HERE / "tangent-output.json").read_text()
    else:
        print(encoded, end="")


if __name__ == "__main__":
    main()
