"""Check the eight marked interpolation minors over F_349 using integer arithmetic."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import zlib

P = 349
N = 12
HERE = Path(__file__).resolve().parent
PATH = Path(__file__).with_suffix(".json")
DIMENSIONS = {
    "1": 588,
    "t": 852,
    "u": 564,
    "ut": 852,
    "y": 984,
    "ty": 696,
    "uy": 1008,
    "uty": 720,
}


def invert(rows):
    size = len(rows)
    assert size and all(len(r) == size for r in rows)
    aug = [v[:] + [int(i == j) for j in range(size)] for i, v in enumerate(rows)]
    det = 1
    for j in range(size):
        pivot = next(i for i in range(j, size) if aug[i][j] % P)
        if pivot != j:
            aug[j], aug[pivot] = aug[pivot], aug[j]
            det = -det
        value = aug[j][j]
        det = det * value % P
        aug[j] = [c * pow(value, -1, P) % P for c in aug[j]]
        for i, row in enumerate(aug):
            if i != j:
                factor = row[j]
                aug[i] = [
                    (c - factor * d) % P for c, d in zip(row, aug[j], strict=True)
                ]
    return det, [r[size:] for r in aug]


def extract(directory):
    def load(name):
        return zlib.decompress((directory / (name + ".recipe.zlib")).read_bytes())

    a, b = load("first_miller_coefficient"), load("signed_miller_bases")
    signed = json.loads(b)
    first = json.loads(a)["marked_coefficient_values"]
    values = {"1": {str(v["candidate"]): v["values"] for v in first}}
    values.update({k: v["marked"] for k, v in signed["coefficients"].items()})
    records = {}
    for name, dim in DIMENSIONS.items():
        v = values[name]
        assert len(v["7"]) == len(v["6"]) == dim
        witness = signed["checks"][name]["joint_evaluation"]
        assert witness["basis_rows"] == witness["coordinates"] == list(range(N))
        rows = [v["7"][i] + v["6"][i] for i in range(N)]
        det, inverse = invert(rows)
        assert det == witness["determinant"]
        records[name] = {"evaluation_rows": rows, "determinant": det}
        if name == "1":
            records[name]["interpolants_in_first_twelve_rows"] = inverse
    return {
        "field": P,
        "candidate_order": [7, 6],
        "power_basis_coordinates_per_point": 6,
        "first_recipe_sha256": sha256(a).hexdigest(),
        "signed_recipe_sha256": sha256(b).hexdigest(),
        "coefficient_spaces": records,
    }


def check(data):
    assert data["field"] == P and data["candidate_order"] == [7, 6]
    assert data["power_basis_coordinates_per_point"] == 6
    assert set(data["coefficient_spaces"]) == set(DIMENSIONS)
    for name, record in data["coefficient_spaces"].items():
        rows = record["evaluation_rows"]
        assert len(rows) == N and all(
            len(r) == N and all(0 <= c < P for c in r) for r in rows
        )
        det, inverse = invert(rows)
        assert det == record["determinant"] and det != 0
        if name == "1":
            assert inverse == record["interpolants_in_first_twelve_rows"]
            for i, coeff in enumerate(inverse):
                for j in range(N):
                    assert sum(coeff[k] * rows[k][j] for k in range(N)) % P == int(
                        i == j
                    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--from-recipes",
        type=Path,
        help="also extract the marked rows from the full bases",
    )
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.from_recipes is None and not args.check:
        parser.error("to generate the certificate, supply --from-recipes")
    data = (
        extract(args.from_recipes)
        if args.from_recipes
        else json.loads(PATH.read_bytes())
    )
    check(data)
    raw = (json.dumps(data, separators=(",", ":")) + "\n").encode()
    if args.check:
        assert raw == PATH.read_bytes()
    else:
        PATH.write_bytes(raw)
    print("Eight rank-12 minors and twelve interpolation identities verified.")


if __name__ == "__main__":
    main()
