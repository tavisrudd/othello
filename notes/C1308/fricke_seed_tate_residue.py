"""Replay the residual unit condition at the fixed Tate line above 349.

The order-six scalar inertia generator at seven has character value five.
Its eigenspace on the two residue packets records the coefficient-conjugate
faithful conditions together for input combinations over F7.
"""

import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

from sage.all import GF, QQ, PolynomialRing, matrix, pari

from fricke_seed_product_order import BASE_DEGREE, DEGREE, canonical_json, field_data
from fricke_seed_virtual_screen import BASIS_SHA256


HERE = Path(__file__).resolve().parent
PRIME = 349
INERTIA_CHARACTER = 5


def residue_models(data, line_polynomial):
    base_polynomial, _, base, _, _, _ = field_data(data)
    ring = PolynomialRing(base, "x")
    cubic = ring([base(row) for row in data["cubic_over_KH"]] + [1])
    roots = base(cubic.discriminant()).sqrt(all=True)
    assert len(roots) == 2
    discriminant_root = roots[0]
    quadratic = [base(row or 0) for row in data["quadratic_over_KH"]]

    z = pari("z")
    compositum, h, _, _ = pari.polcompositum(
        pari.Polrev(line_polynomial, "z"), z*z-94, 1
    )[0]
    assert compositum == base_polynomial
    h_coefficients = [QQ(h.lift().polcoef(i, "z")) for i in range(BASE_DEGREE)]

    finite = GF(PRIME)
    polynomial = PolynomialRing(finite, "T")
    reduced_base = polynomial(data["base_polynomial"])
    assert PRIME % 7 == 6
    models = []
    for z_value, multiplicity in sorted(reduced_base.roots(), key=lambda row: int(row[0])):
        if multiplicity != 1:
            continue

        def evaluate(value):
            return polynomial([finite(v) for v in value.vector()])(z_value)

        h_value = polynomial(h_coefficients)(z_value)
        cubic_mod = polynomial([evaluate(v) for v in cubic.list()])
        quadratic_mod = polynomial([evaluate(v) for v in quadratic] + [1])
        assert quadratic_mod.is_irreducible()
        assert not quadratic_mod[1]
        x_roots = sorted(cubic_mod.roots(multiplicities=False), key=int)
        assert len(x_roots) == 3
        delta = evaluate(discriminant_root)
        x_value = x_roots[0]
        orbit = []
        for _ in range(3):
            orbit.append(x_value)
            x_value = (-cubic_mod[2]-x_value+delta/cubic_mod.derivative()(x_value))/2
        assert x_value == orbit[0] and set(orbit) == set(x_roots)
        residue = GF(PRIME**2, name="y", modulus=quadratic_mod)
        y_value = residue.gen()
        assert y_value**PRIME == -y_value
        exponent = (PRIME**2-1)//7
        generator = next(v for b in range(1, PRIME)
                         if (v := (1+b*y_value)**exponent) != 1)
        assert generator**7 == 1
        logarithms = {generator**i: i for i in range(7)}
        models.append({
            "z": z_value, "h": h_value, "x_orbit": orbit,
            "quadratic": quadratic_mod, "y": y_value, "residue": residue,
            "seventh_roots_log": logarithms, "log_generator": generator,
            "exponent": exponent,
        })
    assert len(models) == 2 and len({model["h"] for model in models}) == 1
    return models


def values_at_orbit(row, model):
    finite = GF(PRIME)
    z = model["z"]
    x_orbit = model["x_orbit"]
    y = model["y"]
    polynomial = PolynomialRing(finite, "T")
    coefficients = [polynomial([finite(QQ(v)) for v in row[i:i+BASE_DEGREE]])(z)
                    for i in range(0, DEGREE, BASE_DEGREE)]
    return [
        sum(c*x_orbit[j % 3]**(i % 3)*((-1)**j*y)**(i//3)
            for i, c in enumerate(coefficients))
        for j in range(6)
    ]


def projected_log(values, model):
    if not all(values):
        raise ValueError("A factor is not a unit at the fixed Tate-line prime.")
    logs = [model["seventh_roots_log"][v**model["exponent"]] for v in values]
    assert all((logs[j]+logs[j+3]) % 7 == 0 for j in range(3))
    return (sum(pow(INERTIA_CHARACTER, -j, 7)*value for j, value in enumerate(logs))
            * pow(6, -1, 7)) % 7


def sum_terms(basis, terms):
    return [sum(sign*basis[i][j] for i, sign in terms) for j in range(DEGREE)]


def check_products(models, basis, relations, products, repair_sources, repair_local, targeted_local):
    rows = relations["result"]["hits_with_exact_norm_and_local_valuation_checks"]
    winner = products["direct_product_check"]["winner"]
    correction = repair_local["direct_replay"]["signed_lift"]
    pool = repair_sources["result"]["selected_sources"]
    assert not any(c for pair in products["direct_product_check"]["coefficients"] for c in pair)
    assert not any(repair_local["direct_replay"]["direct_local_coordinates"])

    def factor_row(terms):
        return [values_at_orbit(sum_terms(basis, terms), model) for model in models]

    original = [(factor_row(rows[i]["basis_terms"]), exponent) for i, exponent in winner]
    original.append((factor_row(rows[0]["basis_terms"]), -sum(e for _, e in winner)))
    repaired = original+[(factor_row(pool[i]["basis_terms"]), e) for i, e in correction]

    def replay(factors):
        coordinates = []
        for index, model in enumerate(models):
            totals = [model["residue"].one() for _ in range(6)]
            linear = 0
            for orbit, exponent in factors:
                values = orbit[index]
                linear += exponent*projected_log(values, model)
                totals = [a*b**exponent for a, b in zip(totals, values)]
            coordinate = projected_log(totals, model)
            assert coordinate == linear % 7
            coordinates.append(coordinate)
        return coordinates

    def coordinates(terms):
        return [projected_log(values, model) for values, model in zip(factor_row(terms), models)]

    finite = GF(7)

    def rank_on_kernel(local_columns, tate_columns):
        local = matrix(finite, local_columns).transpose()
        tate = matrix(finite, tate_columns).transpose()
        assert local.ncols() == tate.ncols()
        rank = local.rank()
        return {
            "columns": int(local.ncols()), "rank_before_Tate": int(rank),
            "kernel_dimension_before_Tate": int(local.ncols()-rank),
            "Tate_rank_on_kernel": int(local.stack(tate).rank()-rank),
        }

    eligible = [row for row in targeted_local["candidates"] if row.get("eligible")]
    alpha = coordinates(rows[0]["basis_terms"])
    ratio_values = []
    for row in eligible:
        beta = coordinates(rows[row["row"]]["basis_terms"])
        ratio_values.append([(x-y) % 7 for x, y in zip(beta, alpha)])
    assert len(eligible) == 17
    repair_columns = repair_local["rows"]
    assert [row["basis_terms"] for row in repair_columns] == [row["basis_terms"] for row in pool]
    repair_values = [coordinates(row["basis_terms"]) for row in pool]
    return {
        "local_seven_kernel": replay(original), "two_prime_repair": replay(repaired),
        "candidate_span_ranks_over_F7": {
            "eligible_ratios": rank_on_kernel(
                [row["additive_coordinates"] for row in eligible], ratio_values,
            ),
            "repair_sources": rank_on_kernel(
                [row["local_coordinates"] for row in repair_columns], repair_values,
            ),
            "repair_sources_preserving_two_valuations": rank_on_kernel(
                [row["local_coordinates"]+row["marked_valuations"] for row in repair_columns],
                repair_values,
            ),
        },
    }


def verify(data, line, basis, prime_source, inputs):
    assert prime_source["result"]["maximal_basis_to_power_basis_determinant_mod_349"] != 0
    assert len(basis) == DEGREE and all(len(row) == DEGREE for row in basis)
    assert all(v.denominator % PRIME for row in basis for v in row)
    models = residue_models(data, line)
    example_rows = {
        "inherited_X": [int(i == BASE_DEGREE) for i in range(DEGREE)],
        "X_plus_Y": [int(i in (BASE_DEGREE, 3*BASE_DEGREE)) for i in range(DEGREE)],
    }
    examples = {name: [projected_log(values_at_orbit(row, model), model) for model in models]
                for name, row in example_rows.items()}
    assert examples["inherited_X"] == [0, 0]
    for model, coordinate in zip(models, examples["X_plus_Y"]):
        values = values_at_orbit(example_rows["X_plus_Y"], model)
        assert projected_log(values[1:]+values[:1], model) == INERTIA_CHARACTER*coordinate % 7
    return {
        "fixed_line_residue_models": [
            {"z": int(m["z"]), "h": int(m["h"]),
             "x_precomposition_orbit_under_scalar_inertia_at_seven": list(map(int, m["x_orbit"])),
             "y_minpoly_ascending": list(map(int, m["quadratic"].list())),
             "order_seven_log_generator_coefficients": m["log_generator"].polynomial().padded_list(2)}
            for m in models
        ],
        "inertia_at_seven_character_value_in_F7": INERTIA_CHARACTER,
        "theta_unit_dimension_over_F49": 1,
        "examples": examples,
        "products": check_products(models, basis, *inputs),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("basis", type=Path, help="basis from fricke_seed_maximal_order.py --export-basis")
    parser.add_argument("--check", action="store_true", help="verify the adjacent certificate")
    args = parser.parse_args()

    raw_basis = args.basis.read_bytes()
    if sha256(raw_basis).hexdigest() != BASIS_SHA256:
        raise SystemExit("The basis differs from the certified maximal-order export.")
    basis = [[Fraction(v) for v in row] for row in json.loads(raw_basis)]
    source_names = ("marked_field", "parity_descent", "prime_349", "targeted_relations", "targeted_products",
                    "repair_sources", "repair_local", "targeted_local")
    source_bytes = [(HERE / f"fricke_{'' if name == 'parity_descent' else 'seed_'}{name}.json")
                    .read_bytes() for name in source_names]
    data, parity, prime_source, *inputs = map(json.loads, source_bytes)
    assert prime_source["maximal_basis_sha256"] == BASIS_SHA256
    assert prime_source["marked_field_sha256"] == sha256(source_bytes[0]).hexdigest()
    assert prime_source["line_field_source_sha256"] == sha256(source_bytes[1]).hexdigest()
    assert inputs[1]["relations_sha256"] == sha256(source_bytes[3]).hexdigest()
    assert inputs[3]["source_sha256"] == sha256(source_bytes[5]).hexdigest()
    assert inputs[4]["relations_sha256"] == sha256(source_bytes[3]).hexdigest()
    assert inputs[4]["basis_sha256"] == BASIS_SHA256
    line = parity["seed_line_field"]["polynomial_ascending"]
    pari.allocatemem(75_000_000, 600_000_000, silent=True)
    result = verify(data, line, basis, prime_source, inputs)
    for model in result["fixed_line_residue_models"]:
        model["order_seven_log_generator_coefficients"] = list(
            map(int, model["order_seven_log_generator_coefficients"])
        )
    output = canonical_json({
        "schema": 1, "maximal_basis_sha256": BASIS_SHA256,
        "source_sha256": {name: sha256(raw).hexdigest()
                          for name, raw in zip(source_names, source_bytes)},
        "result": result,
    })
    if args.check:
        if output != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Tate-line residue certificate differs from replay.")
    else:
        print(output.decode(), end="")


if __name__ == "__main__":
    main()
