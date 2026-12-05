"""Run native and Evolve controls for the signed-cube type-B model."""

from itertools import combinations, permutations, product
import json
from pathlib import Path
import subprocess
import sys

from evolve import run_holdout


AXES = tuple(range(5))


def check_bases(native):
    matrices = []
    for order in permutations(AXES):
        for signs in product((-1, 1), repeat=len(AXES)):
            vertex = [0] * len(AXES)
            matrix = []
            for axis in order:
                vertex[axis] = signs[axis]
                matrix.extend(vertex)
            matrices.append(matrix)
    payload = "".join(" ".join(map(str, row)) + "\n" for row in matrices)
    result = subprocess.check_output([native, "type-b-bases"], input=payload, text=True)
    assert result.startswith("3840 type-B simplex edge matrices")
    print(result, end="")


def vertex_values(center, axis, other=None, sign=0):
    return [
        center[axis] + int(axis < step) + (
            sign * (center[other] + int(other < step)) if other is not None else 0
        )
        for step in range(6)
    ]


def check_holdout(native, runner, root):
    centers = {
        "train": ((0, 0, 0, 0, 0), (4, 2, 0, 4, 2)),
        "holdout": ((2, 4, 0, 2, 4), (4, 4, 2, 2, 0)),
    }
    faces = ((0,), (1,), (2,), (3,), (4,), (5,), (0, 1), (2, 3), (3, 4), (4, 5),
             (0, 5), (0, 1, 2, 3, 4, 5))
    fields = ["value_span", "minimum_residue", "face_dimension"]
    partitions = {}
    for partition, center_list in centers.items():
        inputs = []
        for center in center_list:
            forms = [vertex_values(center, axis) for axis in AXES]
            forms.extend(vertex_values(center, first, second, sign)
                         for first, second in combinations(AXES, 2) for sign in (1, -1))
            inputs.extend([values[step] for step in face] for values in forms for face in faces)
        payload = "".join(" ".join(map(str, row)) + "\n" for row in inputs)
        labels = subprocess.check_output([native, "type-b-wall"], input=payload, text=True)
        partitions[partition] = [
            {
                "id": number,
                "values": [max(row) - min(row), min(row) % 6, len(row) - 1],
                "expected": label == "1",
            }
            for number, (row, label) in enumerate(zip(inputs, labels.splitlines(), strict=True))
        ]
    summary = run_holdout(runner, root, partitions, fields, "type-b-period-wall", "type-b")
    assert summary["evolve"]["holdout_perfect"] == 1
    summary["label"] = "Ergodis checks rank zero modulo both two and three"
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        check_bases(sys.argv[1])
    else:
        check_holdout(sys.argv[1], Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve())
