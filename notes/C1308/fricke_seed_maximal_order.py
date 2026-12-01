"""Saturate the marked product order at its three common ramified primes."""

import argparse
import json
from hashlib import sha256
from pathlib import Path

from sage.all import GF, QQ, ZZ, PolynomialRing, identity_matrix, matrix, pari

from fricke_seed_product_order import (
    BAD_PRIMES,
    basis_bytes,
    field_data,
    product_order,
    products,
    reduce_order,
    screen,
    verify_discriminant,
)


HERE = Path(__file__).parent


def element_with_valuations(nf, p, quadratic):
    primes = list(nf.idealprimedec(p))
    exponents = [int(q.pr_get_e()) - 1 if quadratic else 2 for q in primes]
    factors = pari.matrix(
        len(primes), 2, [v for pair in zip(primes, exponents) for v in pair]
    )
    col = nf.idealappr(factors)
    assert all(int(nf.idealval(col, q)) == e for q, e in zip(primes, exponents))
    assert all(ZZ(v) == v for v in col)
    return list(map(ZZ, col))


def saturation(data):
    base, relative, field, orders, discs, base_element = field_data(data)
    A = product_order(orders)
    original_det = A.det()
    product_disc, common = verify_discriminant(A, base, relative, discs)
    assert common == [2, 7, 47]
    base_disc, quadratic_disc, cubic_disc = discs
    field_disc = (quadratic_disc // base_disc) ** 3 * cubic_disc
    index = ZZ(product_disc // field_disc).sqrtrem()
    assert index == (432964, 0) and field_disc * index[0] ** 2 == product_disc

    # Multiply the three missing elements by the base ring. The additive
    # quotients are killed by p, so each lattice update needs just two rows.
    base_nf = pari.nfinit([base, BAD_PRIMES])
    ring = PolynomialRing(QQ, "z")
    base_order = [field(ring(u.lift())) for u in base_nf.nf_get_zk()]
    abs_polys = [data["quartic_over_octic_absolute"], data["cubic_over_KH_absolute"]]
    nfs = [pari.nfinit([pari.Polrev(f, "x"), BAD_PRIMES]) for f in abs_polys]
    witnesses = {}
    for p in common:
        coords = [element_with_valuations(nf, p, i == 0) for i, nf in enumerate(nfs)]
        values = [
            [
                sum(c * row[j] for c, row in zip(col, order))
                for j in range(len(order[0]))
            ]
            for col, order in zip(coords, orders)
        ]
        multiples = [[u * x for x in values[0]] for u in base_order]
        numerators = products(multiples, [values[1]])
        integral = numerators * A.inverse()
        assert integral.denominator() == 1
        reductions = integral.change_ring(ZZ).change_ring(GF(p)).echelon_form()
        lifts = [[ZZ(v) for v in r] for r in reductions if r]
        assert len(lifts) == 2
        rows = (p * identity_matrix(ZZ, 96)).stack(matrix(ZZ, lifts))
        H = rows.hermite_form(include_zero_rows=False)
        assert abs(H.det()) * p**2 == p**96
        A = (H / p) * A
        witnesses[p] = {
            "dimension_added_mod_p": len(lifts),
            "subfield_coordinates": [list(map(int, v)) for v in coords],
        }

    assert A.det() ** 2 * product_disc == field_disc * original_det**2
    reduced = reduce_order(data, A)
    results = screen(data, reduced, field, relative, base_element)
    return reduced, {
        "absolute_discriminant": str(field_disc),
        "discriminant_factors": [
            [p, int(ZZ(field_disc).valuation(p))] for p in BAD_PRIMES
        ],
        "index_in_maximal_order": int(index[0]),
        "saturation": witnesses,
        "search": results,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--check", action="store_true", help="verify the adjacent certificate"
    )
    parser.add_argument("--export-basis", type=Path)
    args = parser.parse_args()
    data = json.loads((HERE / "fricke_seed_marked_field.json").read_text())
    pari.allocatemem(100_000_000, 700_000_000, silent=True)
    basis, result = saturation(data)
    encoded_basis = basis_bytes(basis)
    result["basis_sha256"] = sha256(encoded_basis).hexdigest()
    if args.export_basis:
        args.export_basis.write_bytes(encoded_basis)
    output = json.dumps(result, sort_keys=True, indent=2) + "\n"
    if args.check:
        assert output == Path(__file__).with_suffix(".json").read_text()
        print("Maximal order and bounded search verified")
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
