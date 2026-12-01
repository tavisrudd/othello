"""Check the reciprocal polarization determinants and the product metric."""

import argparse
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path

from sage.all import EllipticCurve, PolynomialRing, QQ, ZZ, hilbert_symbol, matrix


HERE = Path(__file__).resolve().parent


def hasse_at(diagonal, prime):
    symbol = 1
    for a, b in combinations(diagonal, 2):
        symbol *= hilbert_symbol(a, b, prime)
    return int(symbol)


def certificate():
    fixtures = ["../C1307/frobenius-intersection.json", "reciprocal_pair.json"]
    files = [(HERE / path).read_bytes() for path in fixtures]
    calibration, pencil = map(json.loads, files)
    # The two elliptic sums on the genus-two curve calibrate disjoint edges.
    first, second = calibration["degree_calibration"]
    assert first == list(reversed(second)) and first == [["15", "-57"], ["15", "57"]]
    example, = [row for row in pencil["examples"] if row["curve"] == "176c2"]
    assert example["z"] == "-11" and example["reciprocal_z"] == "-729/11"
    j_values = {}
    for row in pencil["examples"]:
        j = EllipticCurve(QQ, row["a"]).j_invariant()
        z = QQ(row["z"])
        assert z * QQ(row["reciprocal_z"]) == 729
        assert j == (z + 27) * (z + 243)**3 / z**3
        assert not j.is_integral()
        j_values[row["curve"]] = str(j)
    assert j_values["176c2"] == "-199794688/1331"

    edges = matrix(ZZ, [[int(i == j) - int(j == 5) for j in range(6)] for i in range(5)])
    gram = edges * edges.transpose()
    assert gram.det() == 6
    # In the unit root lattice two disjoint edges have Gram determinant 4.
    # The geometric degree is 16, so the positive form has scale 2.
    disjoint = matrix(ZZ, [[1, -1, 0, 0, 0, 0], [0, 0, 1, -1, 0, 0]])
    degree = (disjoint * disjoint.transpose()).det()
    assert degree == 4 and 16/degree == 4
    root_form = 2*gram
    source_form = 3*root_form
    degrees = [source_form.det(), root_form.det()]
    assert degrees == [46656, 192]
    square_classes = [int(degree.squarefree_part()) for degree in degrees]
    assert square_classes == [1, 3]
    # Successive leading principal minors of G are 2,3,4,5,6.
    diagonal = []
    previous = QQ.one()
    for size in range(1, 6):
        minor = gram[:size, :size].det()
        diagonal.append(minor/previous)
        previous = minor
    local = {}
    for prime in (2, 3, 7, 11, 47):
        symbols = [hasse_at([scale*d for d in diagonal]*2, prime) for scale in (6, 2)]
        assert symbols[0]*symbols[1] == hilbert_symbol(3, -1, prime)
        local[str(prime)] = symbols
    assert local["3"][0] != local["3"][1] and local["7"][0] == local["7"][1]

    field = PolynomialRing(QQ, "t").fraction_field()
    t = field.gen()
    product_metric = matrix(field, [[0, 1], [1, 0]])
    centered_euler = matrix(field, [[0, 2*t**2], [2, 0]])
    corrected = product_metric * centered_euler
    root_basis = matrix(field, [[1, 1], [1/t, -1/t]]) / 2
    assert corrected == matrix.diagonal(field, [2, 2*t**2])
    assert root_basis.transpose()*corrected*root_basis == matrix.identity(field, 2)
    assert root_basis.transpose()*product_metric*root_basis == matrix.diagonal(
        field, [1/(2*t), -1/(2*t)])
    # At q=3 multiplication by h identifies the forms of the two partners.
    h_at_three = matrix(QQ, [[0, 3], [1, 0]])
    raw = matrix(QQ, [[0, 1], [1, 0]])
    normalized = raw * (2*h_at_three)
    for pairing in (raw, normalized):
        assert h_at_three.transpose() * pairing * h_at_three == 3*pairing
    assert h_at_three**2 == 3*matrix.identity(QQ, 2)
    return {
        "inputs_sha256": {p: sha256(b).hexdigest() for p, b in zip(fixtures, files)},
        "nonintegral_j": j_values, "root_gram": [list(map(int, row)) for row in gram],
        "source_and_partner_degrees": list(map(int, degrees)),
        "source_and_partner_square_classes": square_classes,
        "doubled_hasse_source_and_partner": local, "both_corrected_branch_weights": [1, 1],
        "q_three_pairing_and_euler_isometry_on_fibre": [list(map(int, row)) for row in h_at_three],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = json.dumps(certificate(), sort_keys=True, separators=(",", ":")) + "\n"
    if args.check:
        if output != Path(__file__).with_suffix(".json").read_text():
            raise SystemExit("Reciprocal polarization certificate differs from replay")
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
