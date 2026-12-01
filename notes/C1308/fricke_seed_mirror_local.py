"""Evaluate mirror units at the three shallow Kummer depths above seven.

Inputs are JSON lists of 96 rational tower coordinates z^k X^j Y^i, as in
fricke_seed_mirror_field.py --export-starter. They must be integral at seven;
no integrality elsewhere is required. The lattice is saturated only at seven.
The local ring is O_F/7, of length 48 with residue field F_49; no compositum
modulus is used. Coordinates of T f'/f at depths 1, 13, 19 describe the tame
character component for F_7-rational inputs, but not arbitrary F_49-linear
combinations. For a local unit, simultaneous vanishing detects membership
of its projected class in the image of depth 25.
"""

import argparse
from hashlib import sha256
import json
from pathlib import Path

from sage.all import GF, QQ, ZZ, PolynomialRing, identity_matrix, matrix, pari, vector
from fricke_seed_product_order import (
    BAD_PRIMES,
    DEGREE,
    canonical_json,
    field_data,
    product_order,
    products,
    verify_discriminant,
)
from fricke_seed_maximal_order import element_with_valuations

HERE = Path(__file__).resolve().parent


def compute(vectors):
    pari.allocatemem(200_000_000, 1_000_000_000, silent=True)
    raw = (HERE / "fricke_seed_mirror_field.json").read_bytes()
    mirror = json.loads(raw)["result"]["models"]
    original = json.loads((HERE / "fricke_seed_marked_field.json").read_bytes())
    data = {
        "base_polynomial": original["base_polynomial"],
        "quadratic_over_KH": mirror["quadratic"]["relative_nonleading_coefficients"],
        "cubic_over_KH": mirror["cubic"]["relative_nonleading_coefficients"],
        "quartic_over_octic_absolute": mirror["quadratic"][
            "absolute_polynomial_ascending"
        ],
        "cubic_over_KH_absolute": mirror["cubic"]["absolute_polynomial_ascending"],
    }
    base, relative, K, orders, discs, _ = field_data(data)
    basis = product_order(orders)
    original_det = basis.det()
    product_discriminant, _ = verify_discriminant(basis, base, relative, discs)
    # The two generators below add the index-7² part of the maximal order.
    base_nf = pari.nfinit([base, BAD_PRIMES])
    zring = PolynomialRing(QQ, "z")
    base_order = [K(zring(u.lift())) for u in base_nf.nf_get_zk()]
    nfs = [
        pari.nfinit([pari.Polrev(data[key], "x"), BAD_PRIMES])
        for key in ("quartic_over_octic_absolute", "cubic_over_KH_absolute")
    ]
    witnesses = [element_with_valuations(nf, 7, i == 0) for i, nf in enumerate(nfs)]
    factors = [
        [sum(c * row[j] for c, row in zip(col, order)) for j in range(len(order[0]))]
        for col, order in zip(witnesses, orders)
    ]
    multiples = [[u * x for x in factors[0]] for u in base_order]
    numerators = products(multiples, [factors[1]])
    integral = numerators * basis.inverse()
    assert integral.denominator() == 1
    reductions = integral.change_ring(ZZ).change_ring(GF(7)).echelon_form()
    lifts = [[ZZ(v) for v in row] for row in reductions if row]
    assert len(lifts) == 2
    saturation = (
        (7 * identity_matrix(ZZ, DEGREE))
        .stack(matrix(ZZ, lifts))
        .hermite_form(include_zero_rows=False)
    )
    basis = (saturation / 7) * basis
    local_disc_exponent = ZZ(product_discriminant).valuation(7) + 2 * (
        basis.det().valuation(7) - original_det.valuation(7)
    )
    conductor_raw = (HERE / "fricke_seed_torus_conductor.json").read_bytes()
    assert (
        local_disc_exponent
        == json.loads(conductor_raw)["absolute_discriminant_exponents"]["7"]
    )
    inverse = basis.inverse()
    q = [a * b / 7 for a in factors[0] for b in factors[1]]
    roots = K(94).sqrt(all=True)
    assert len(roots) == 2
    a = roots[0]
    R = PolynomialRing(K, "x")
    cubic = R([K(row) for row in data["cubic_over_KH"]] + [1])
    C = R.quotient(cubic, "xbar")
    S = PolynomialRing(C, "y")
    quadratic = S([C(K(row) if row else 0) for row in data["quadratic_over_KH"]] + [1])
    T = S.quotient(quadratic, "ybar")

    def element(row):
        return T([C(row[i * 3 : (i + 1) * 3]) for i in range(2)])

    def coords(value):
        return vector(
            QQ,
            [
                c
                for y in value.lift().padded_list(2)
                for x in y.lift().padded_list(3)
                for c in x.vector()
            ],
        )

    def tower(row):
        return element([K(row[j : j + 16]) for j in range(0, DEGREE, 16)])

    q_element = element(q)
    a_element = T(a)

    def multiplication(value):
        return matrix(
            QQ, [coords(tower(row) * value) * inverse for row in basis.rows()]
        )

    q_mat, a_mat = multiplication(q_element), multiplication(a_element)

    def reduce_matrix(mat):
        assert mat.denominator() % 7 != 0
        return mat.change_ring(GF(7))

    q_mat, a_mat = map(reduce_matrix, (q_mat, a_mat))
    finite = GF(7)
    one_q = vector(QQ, [1] + [0] * 95) * inverse
    assert one_q.denominator() % 7 != 0
    one = one_q.change_ring(finite)
    rows = []
    current = one
    for _ in range(48):
        rows.extend((current, current * a_mat))
        current *= q_mat
    assert not current
    qcoords = matrix(finite, rows)
    assert qcoords.rank() == DEGREE
    # Frobenius on the cyclic cubic together with quadratic conjugation gives
    # a generator of inertia. A different cubic orientation inverts both the
    # generator and its tame character, leaving the projection unchanged.
    disc = K(cubic.discriminant()).sqrt(all=True)
    assert len(disc) == 2
    x = C.gen()
    other_x = (-C(cubic[2]) - x + C(disc[0]) / C(cubic.derivative()(x))) / 2
    assert cubic(other_x) == 0 and other_x != x
    y = T.gen()
    other_y = -y - T(C(quadratic[1]))

    def apply_g(value):
        return sum(
            T(C(part.lift()(other_x))) * other_y**i
            for i, part in enumerate(value.lift().padded_list(2))
        )

    orbit = []
    value = q_element
    for _ in range(6):
        row = coords(value) * inverse
        assert row.denominator() % 7 != 0
        orbit.append(row.change_ring(finite))
        value = apply_g(value)
    assert value == q_element
    linear = orbit[1] * qcoords.inverse()
    assert not linear[:2] and linear[3] == 0
    scale = linear[2]
    assert scale.multiplicative_order() == 6
    t = vector(finite, DEGREE)
    for j, row in enumerate(orbit):
        t += row * scale ** (-j) / finite(6)
    t_exp = t * qcoords.inverse()
    q_power = identity_matrix(finite, DEGREE)
    t_mat = matrix(finite, DEGREE)
    for j in range(48):
        t_mat += q_power * (
            t_exp[2 * j] * identity_matrix(finite, DEGREE) + t_exp[2 * j + 1] * a_mat
        )
        q_power *= q_mat
    t_rows = []
    current = one
    for _ in range(48):
        t_rows.extend((current, current * a_mat))
        current *= t_mat
    tcoords = matrix(finite, t_rows)
    assert not current and tcoords.rank() == DEGREE
    residue = finite.extension(PolynomialRing(finite, "u")([-finite(94), 0, 1]), "abar")
    ar = residue.gen()
    series = PolynomialRing(residue, "T")
    Tvar = series.gen()
    modulus = Tvar**25

    def evaluate_series(f):
        if not f[0]:
            return {"unit": False}
        logarithmic = Tvar * f.derivative() * f.inverse_mod(modulus) % modulus
        pairs = [
            [int(c) for c in logarithmic[n].polynomial().padded_list(2)]
            for n in (1, 13, 19)
        ]
        return {
            "unit": True,
            "shallow_logarithmic_coordinates": pairs,
            "depth_25_condition": all(not any(pair) for pair in pairs),
        }

    def evaluate_row(row):
        coefficients = vector(QQ, row) * inverse
        if coefficients.denominator() % 7 == 0:
            raise ValueError(
                "Input is not integral at the unique mirror prime above seven"
            )
        local = coefficients.change_ring(finite) * tcoords.inverse()
        f = series(
            [residue(local[2 * i]) + residue(local[2 * i + 1]) * ar for i in range(25)]
        )
        return evaluate_series(f)

    one_row = [1] + [0] * 95
    neg_row = list(coords(T(1) + q_element))
    pos_row = list(coords((T(1) + q_element) ** 7))
    controls = [evaluate_row(row) for row in (one_row, neg_row, pos_row)]
    assert controls[0]["depth_25_condition"] and not controls[1]["depth_25_condition"]
    assert controls[2]["depth_25_condition"]
    # These are actual local units: t and sqrt(94) are represented in O_F/7,
    # so each series has a lift to the verified seven-maximal lattice.
    generators = [1 + c * Tvar**n for n in (1, 13, 19) for c in (residue.one(), ar)]

    def flattened(f):
        pairs = evaluate_series(f)["shallow_logarithmic_coordinates"]
        return vector(finite, [c for pair in pairs for c in pair])

    coordinate_matrix = matrix(finite, [flattened(f) for f in generators])
    assert coordinate_matrix.rank() == 6
    standard_controls = []
    for i in range(6):
        target = vector(finite, [int(i == j) for j in range(6)])
        powers = coordinate_matrix.solve_left(target)
        product = series.one()
        for f, exponent in zip(generators, powers):
            product = product * pow(f, int(exponent), modulus) % modulus
        assert flattened(product) == target
        standard_controls.append(list(map(int, flattened(product))))
    product = series.one()
    for f in generators:
        product = product * f % modulus
    assert flattened(product) == sum(
        (flattened(f) for f in generators), vector(finite, 6)
    )
    seventh = pow(1 + Tvar, 7, modulus)
    assert not flattened(seventh)
    assert flattened(product * seventh % modulus) == flattened(product)
    starter_check = None
    if (
        len(vectors) == 1
        and sha256(canonical_json(vectors[0])).hexdigest()
        == json.loads(raw)["result"]["crt_starter"]["tower_row_sha256"]
    ):
        # The displayed local lattice test independently proves alpha-1 lies
        # in 49 O_F. Since v_F(7)=48, log and exp give a seventh root in U_48.
        starter_difference = vector(QQ, [QQ(c) for c in vectors[0]]) - vector(
            QQ, one_row
        )
        assert ((starter_difference / 49) * inverse).denominator() % 7 != 0
        starter_check = {
            "alpha_minus_one_divisible_by_49": True,
            "local_seventh_power_by_logarithm": True,
        }
    inputs = json.dumps(vectors, sort_keys=True, separators=(",", ":")).encode()
    return {
        "schema": 1,
        "mirror_field_sha256": sha256(raw).hexdigest(),
        "conductor_certificate_sha256": sha256(conductor_raw).hexdigest(),
        "local_discriminant_exponent": int(local_disc_exponent),
        "inputs_sha256": sha256(inputs).hexdigest(),
        "local_e": 48,
        "local_f": 2,
        "tame_scale": int(scale),
        "coordinate_rank": DEGREE,
        "residue_sqrt94_choice": [str(c) for c in a.vector()],
        "controls": controls,
        "standard_coordinate_controls": standard_controls,
        "control_product_additive": True,
        "seventh_power_in_symbol_kernel": True,
        "starter_logarithm_check": starter_check,
        "results": [evaluate_row([QQ(c) for c in row]) for row in vectors],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "vectors",
        type=Path,
        nargs="?",
        help="JSON list of 96-entry tower-coordinate vectors",
    )
    parser.add_argument(
        "--starter", type=Path, help="single 96-entry exported starter row"
    )
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.starter and args.vectors:
        parser.error("choose a vector list or a starter row")
    if args.starter:
        vectors = [json.loads(args.starter.read_text())]
    elif args.vectors:
        vectors = json.loads(args.vectors.read_text())
    elif args.check:
        from fricke_seed_mirror_field import verify

        source = json.loads((HERE / "fricke_seed_marked_field.json").read_bytes())
        line = json.loads((HERE / "fricke_parity_descent.json").read_bytes())[
            "seed_line_field"
        ]["polynomial_ascending"]
        generated, starter = verify(source, line)
        assert (
            generated
            == json.loads((HERE / "fricke_seed_mirror_field.json").read_bytes())[
                "result"
            ]
        )
        vectors = [starter]
    else:
        vectors = []
    output = json.dumps(compute(vectors), sort_keys=True, separators=(",", ":")) + "\n"
    if args.check:
        if output != Path(__file__).with_suffix(".json").read_text():
            raise SystemExit("Mirror local certificate differs from replay")
        print("Mirror local certificate verified")
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
