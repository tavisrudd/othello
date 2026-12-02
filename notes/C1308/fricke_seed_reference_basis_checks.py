"""Verify the anchor and four-point interpolation minors for the Miller reference space."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import zlib

from fricke_seed_marked_basis_checks import P, invert

PATH = Path(__file__).with_suffix(".json")
CUSP = PATH.with_name("fricke_seed_toric_section_cusp.json")
# Pole orders of the monomials at O, denominator orders downstairs, initial numerator orders.
ORDERS = {
    "1": (0, 47, 12),
    "u": (188, 47, 36),
    "t": (94, 47, 24),
    "ut": (282, 0, 0),
    "y": (141, 47, 30),
    "ty": (235, 47, 42),
    "uy": (329, 0, 6),
    "uty": (423, 0, 18),
}


def check_cusp_chart():
    # The earlier uniformizer is W=R³/(t/y), with j(R) the other neighbour.
    data = json.loads(CUSP.read_bytes())["coordinate_units"]
    t, y = (data[k]["nonzero_terms_of_unit"] for k in ("t", "y_ordered"))
    assert [data[k]["pole_order"] for k in ("t", "y_ordered", "z_other")] == [
        94,
        141,
        16,
    ]
    assert all(n >= 94 for n, _ in t[1:] + y[1:])
    t0, y0 = t[0][1], y[0][1]
    z0 = t0 * pow(y0, -1, P) % P
    r0 = pow(data["z_other"]["nonzero_terms_of_unit"][0][1], -1, P)
    assert pow(r0, 3, P) == z0
    # q²=R. The sign is fixed by x*q^47 = 1/(4*a) at this cusp.
    a = -16 % P
    roots = [c for c in range(P) if c * c % P == r0]
    roots = [c for c in roots if 4 * t0**4 * pow(c, 47, P) % P == pow(4 * a, -1, P)]
    assert roots == [a] and pow(a, 6, P) == z0
    assert 2 * t0 * z0**2 % P == 2 * y0 * z0**3 % P == P - 1


def extract(path):
    raw = zlib.decompress(path.read_bytes())
    basis = json.loads(raw)
    groups = basis["reference_group_dimensions"]
    first_odd = sum(groups[:2])
    marked = basis["marked_values"]
    points = basis["four_point_minor"]
    rows = []
    for i in points["basis_rows"]:
        v = marked["7"][i] + marked["6"][i]
        sign = 1 if i < first_odd else -1
        rows.append(v + [sign * x % P for x in v])
    return {
        "recipe_sha256": sha256(raw).hexdigest(),
        "independent_cusp_chart_sha256": sha256(CUSP.read_bytes()).hexdigest(),
        "reference_group_dimensions": groups,
        "reduced_fibre_dimensions": [
            len(v["free_rows"]) for v in basis["reduced_fibre_kernels"].values()
        ],
        "anchor_orders": basis["anchor_orders"],
        "anchor_basis_rows": basis["anchor_kernel"]["pivot_rows"],
        "anchor_minor": basis["anchor_minor_rows"],
        "anchor_determinant": basis["anchor_minor_determinant"],
        "four_point_basis_rows": points["basis_rows"],
        "four_point_minor": rows,
        "four_point_determinant": points["determinant"],
        "four_point_interpolants": points["interpolants"],
    }


def check(record):
    assert (
        record["independent_cusp_chart_sha256"] == sha256(CUSP.read_bytes()).hexdigest()
    )
    check_cusp_chart()
    assert record["reduced_fibre_dimensions"] == [576, 576, 1128]
    assert record["reference_group_dimensions"] == [559, 558, 1094]
    seen = set()
    parity_classes = []
    for group in (("1", "u"), ("t", "ut"), ("y", "ty", "uy", "uty")):
        degrees = set()
        for name in group:
            pole, den, initial = ORDERS[name]
            offset = 282 - pole + 8 * (initial - den)
            end = den + (pole + 69 - 282 + 7) // 8
            assert record["anchor_orders"][name] == {
                "frame_offset": offset,
                "numerator_orders": [initial, end],
            }
            jets = set(range(offset, 69, 8))
            assert end - initial == len(jets) and jets.isdisjoint(seen)
            seen.update(jets)
            degrees.update(jets)
        parity_classes.append(degrees)
    assert seen == set(range(69))
    assert len(record["anchor_minor"]) == len(set(record["anchor_basis_rows"])) == 69
    for i, row in zip(record["anchor_basis_rows"], record["anchor_minor"], strict=True):
        assert 0 <= i < 2280
        supported = parity_classes[0 if i < 576 else 1 if i < 1152 else 2]
        assert all(value == 0 for j, value in enumerate(row) if j not in supported)
    det, _ = invert(record["anchor_minor"])
    assert det == record["anchor_determinant"] != 0
    rows = record["four_point_minor"]
    assert len(rows) == len(set(record["four_point_basis_rows"])) == 24
    for i, row in zip(record["four_point_basis_rows"], rows, strict=True):
        assert 0 <= i < 2211
        sign = 1 if i < 1117 else -1
        assert row[12:] == [sign * x % P for x in row[:12]]
    det, inverse = invert(rows)
    assert (
        det == record["four_point_determinant"] != 0
        and inverse == record["four_point_interpolants"]
    )
    for i, coeff in enumerate(inverse):
        assert [
            sum(c * v[j] for c, v in zip(coeff, rows, strict=True)) % P
            for j in range(24)
        ] == [int(i == j) for j in range(24)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-recipe", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not args.check and not args.from_recipe:
        parser.error("generation requires --from-recipe")
    record = (
        extract(args.from_recipe) if args.from_recipe else json.loads(PATH.read_bytes())
    )
    check(record)
    raw = (json.dumps(record, separators=(",", ":")) + "\n").encode()
    if args.check:
        assert PATH.read_bytes() == raw
    else:
        PATH.write_bytes(raw)
    print("Verified the 69 anchor jets and all 24 marked interpolation identities.")


if __name__ == "__main__":
    main()
