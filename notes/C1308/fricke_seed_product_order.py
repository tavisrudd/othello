"""Build the integral product order and screen short elements of the marked field."""

import argparse
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path

from sage.all import (ComplexField, NumberField, PolynomialRing, QQ, RealField,
                      ZZ, identity_matrix, matrix, pari)

HERE = Path(__file__).resolve().parent
BAD_PRIMES = (2, 7, 11, 47, 349)
BASE_DEGREE = 16
DEGREE = 96
EMBEDDING_BITS = 768
ROUNDING_BITS = 256


def canonical_json(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()


def basis_bytes(basis):
    return canonical_json([[str(value) for value in row] for row in basis])


def supported_discriminant(nf):
    disc = abs(ZZ(nf[2]))
    remainder = disc
    for prime in BAD_PRIMES:
        remainder //= prime**disc.valuation(prime)
    assert remainder == 1
    return disc


def coordinates(poly, degree, variable):
    return [poly.polcoef(i, variable) for i in range(degree)]


def field_data(data):
    base_poly = data["base_polynomial"]
    relative = [data["quadratic_over_KH"], data["cubic_over_KH"]]
    absolute = [data["quartic_over_octic_absolute"], data["cubic_over_KH_absolute"]]
    assert [len(base_poly), *map(len, relative), *map(len, absolute)] == [17, 2, 3, 33, 49]
    z = pari("z")
    base = pari.Polrev(base_poly, "z")

    def base_element(row):
        return pari.Mod(pari.Polrev([pari(str(value)) for value in row], "z"), base)

    polys = [pari.Polrev([base_element(row) for row in coeffs] + [1], "y")
             for coeffs in relative]
    coercion = PolynomialRing(QQ, "z")
    field = NumberField(coercion(base_poly), "a")
    orders = []
    discs = [supported_discriminant(pari.nfinit([base, BAD_PRIMES]))]
    for absolute_poly, relative_poly in zip(absolute, polys):
        nf = pari.nfinit([pari.Polrev(absolute_poly, "x"), BAD_PRIMES])
        discs.append(supported_discriminant(nf))
        degree = int(relative_poly.poldegree())
        root = pari.Mod(pari("y"), relative_poly)
        assert pari.Polrev(absolute_poly, "x").subst("x", root) == 0
        rows = []
        for element in nf.nf_get_zk():
            poly = element.lift().subst("x", root).lift()
            rows.append([field(coercion([QQ(c) for c in coordinates(coef.lift(), BASE_DEGREE, z)]))
                         for coef in coordinates(poly, degree, "y")])
        orders.append(rows)
    return base, polys, field, orders, discs, base_element


def products(left, right):
    return matrix(QQ, [sum((list((a*b).vector()) for a in row for b in col), [])
                       for row in left for col in right])


def product_order(orders):
    quadratic, cubic = orders
    assert quadratic[0][0] and not quadratic[0][1]
    mixed = next(element for element in quadratic[1:] if element[1])
    subbasis = products([quadratic[0], mixed], cubic)
    generators = products(quadratic, cubic)
    assert subbasis.nrows() == subbasis.ncols() == DEGREE
    relative = generators * subbasis.inverse()
    denominator = relative.denominator()
    integral = (denominator * relative).change_ring(ZZ)
    hnf = denominator * identity_matrix(ZZ, DEGREE)
    for offset in range(0, integral.nrows(), DEGREE):
        hnf = hnf.stack(integral[offset:offset+DEGREE]).hermite_form(include_zero_rows=False)
    assert hnf.nrows() == DEGREE and hnf.is_triangular("upper") and all(hnf.diagonal())
    return hnf * subbasis / denominator


def verify_discriminant(basis, base, relative, subfield_discs):
    base_disc, quadratic_disc, cubic_disc = subfield_discs
    relative_quadratic = quadratic_disc // base_disc**2
    relative_cubic = cubic_disc // base_disc**3
    assert relative_quadratic * base_disc**2 == quadratic_disc
    assert relative_cubic * base_disc**3 == cubic_disc
    expected = base_disc**6 * relative_quadratic**3 * relative_cubic**2

    # Compute the same discriminant in the tensor power basis and change basis.
    power_disc = abs(ZZ(pari.poldisc(base)))**6
    for poly, exponent in zip(relative, (3, 2)):
        power_disc *= abs(ZZ(pari.norm(pari.poldisc(poly))))**exponent
    assert abs(basis.det())**2 * power_disc == expected
    return expected, [p for p in BAD_PRIMES if relative_quadratic % p == relative_cubic % p == 0]


def reduce_order(data, basis):
    complex_field = ComplexField(EMBEDDING_BITS)
    real_field = RealField(EMBEDDING_BITS)
    sqrt_two = real_field(2).sqrt()
    polys = PolynomialRing(complex_field, "w")
    w = polys.gen()
    embeddings = []
    for z in polys(data["base_polynomial"]).roots(multiplicities=False):
        if z.imag() < 0:
            continue
        coefficients = [[sum(complex_field(QQ(t))*z**i for i, t in enumerate(row))
                         for row in data[key]]
                        for key in ("quadratic_over_KH", "cubic_over_KH")]
        ys = (w**2 + polys(coefficients[0])).roots(multiplicities=False)
        xs = (w**3 + polys(coefficients[1])).roots(multiplicities=False)
        for y in ys:
            for x in xs:
                if z.imag() == 0 and (y.imag() < 0 or (y.imag() == 0 and x.imag() < 0)):
                    continue
                values = [z**k * y**i * x**j for i in range(2) for j in range(3)
                          for k in range(BASE_DEGREE)]
                if all(value.imag() == 0 for value in (z, y, x)):
                    embeddings.append([value.real() for value in values])
                else:
                    embeddings.extend([[sqrt_two * value.real() for value in values],
                                       [sqrt_two * value.imag() for value in values]])
    assert len(embeddings) == DEGREE
    minkowski = basis.change_ring(real_field) * matrix(real_field, embeddings).transpose()
    scale = 2**ROUNDING_BITS
    rounded = matrix(ZZ, DEGREE, DEGREE, [(v * scale).round() for v in minkowski.list()])
    reduced, transform = rounded.LLL(transformation=True)
    assert reduced == transform * rounded and abs(transform.det()) == 1
    return transform * basis


def candidates():
    for i in range(DEGREE):
        yield ((i, 1),)
    for i, j in combinations(range(DEGREE), 2):
        for sign in (1, -1):
            yield ((i, 1), (j, sign))


def norm_by_multiplication(data, field, row):
    """Check one resultant norm via a six-dimensional multiplication matrix."""
    def coefficient(values):
        return sum((QQ(value) * field.gen()**i for i, value in enumerate(values)),
                   field.zero())

    ring = PolynomialRing(field, "t")
    cubic = ring([coefficient(values) for values in data["cubic_over_KH"]] + [1])
    algebra = ring.quotient(cubic, "v")
    v = algebra.gen()
    a, b = algebra(ring(row[:3])), algebra(ring(row[3:]))
    y0, y1 = map(coefficient, data["quadratic_over_KH"])
    rows = []
    for power in range(3):
        rows.append((a * v**power).lift().padded_list(3) +
                    (b * v**power).lift().padded_list(3))
    for power in range(3):
        rows.append((-y0 * b * v**power).lift().padded_list(3) +
                    ((a-y1*b) * v**power).lift().padded_list(3))
    return matrix(field, rows).det().norm()


def screen(data, basis, field, relative, base_element):
    field_coeffs = [
        [sum((v * field.gen()**i for i, v in enumerate(row[j:j+BASE_DEGREE])), field.zero())
         for j in range(0, DEGREE, BASE_DEGREE)] for row in basis
    ]
    coefficients = [
        tuple(pari.Polrev([base_element(row[j:j+BASE_DEGREE])
                          for j in range(offset, offset+3*BASE_DEGREE, BASE_DEGREE)], "y")
              for offset in (0, 3*BASE_DEGREE)) for row in basis
    ]
    quadratic, cubic = relative
    constant, linear = coordinates(quadratic, 2, "y")
    count = 0
    nonseparable = 0
    supported = 0
    best = None
    digest = sha256()
    for terms in candidates():
        a, b = map(sum, zip(*[(s*coefficients[i][0], s*coefficients[i][1]) for i, s in terms]))
        norm = ZZ(pari.norm(pari.polresultant(cubic, a*a-linear*a*b+constant*b*b, "y")))
        assert norm
        cofactor = abs(norm)
        for prime in BAD_PRIMES:
            cofactor //= prime**cofactor.valuation(prime)

        # A(X) + Y B(X) is a product from the proper subfields precisely
        # when the coefficient rows of A and B are dependent over KH.
        row = [sum(s*field_coeffs[i][j] for i, s in terms) for j in range(6)]
        independent = any(row[i]*row[j+3] != row[j]*row[i+3]
                          for i, j in combinations(range(3), 2))
        nonseparable += int(independent)
        supported += int(independent and cofactor == 1)
        count += 1
        digest.update(canonical_json([terms, int(norm), int(cofactor), independent]))
        if independent:
            result = (int(cofactor), terms, int(norm))
            if best is None or result < best:
                best = result
    assert count == DEGREE**2 and best is not None
    cofactor, terms, norm = best
    row = [sum(s*field_coeffs[i][j] for i, s in terms) for j in range(6)]
    assert norm_by_multiplication(data, field, row) == norm
    return {
        "candidate_count": count,
        "nonseparable_count": nonseparable,
        "bad_prime_supported_nonseparable_count": supported,
        "ordered_screen_sha256": digest.hexdigest(),
        "minimum_nonseparable_cofactor": {
            "bits": cofactor.bit_length(), "cofactor": str(cofactor), "norm": str(norm),
            "basis_terms": terms,
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify the adjacent certificate")
    parser.add_argument("--export-basis", type=Path, help="write the exact reduced basis to this path")
    args = parser.parse_args()
    source = HERE / "fricke_seed_marked_field.json"
    source_bytes = source.read_bytes()
    data = json.loads(source_bytes)
    pari.allocatemem(100_000_000, 600_000_000, silent=True)
    base, relative, field, orders, discs, base_element = field_data(data)
    basis = product_order(orders)
    disc, possible_index_primes = verify_discriminant(basis, base, relative, discs)
    reduced = reduce_order(data, basis)
    serialized_basis = basis_bytes(reduced)
    output = canonical_json({
        "schema": 1,
        "marked_field_sha256": sha256(source_bytes).hexdigest(),
        "rank": DEGREE,
        "bad_primes": BAD_PRIMES,
        "subfield_absolute_discriminants": list(map(str, discs)),
        "product_order_absolute_discriminant": str(disc),
        "possible_index_primes": possible_index_primes,
        "basis_coordinate_order": "Y^i X^j z^k, index 16*(3*i+j)+k",
        "reduced_basis_sha256": sha256(serialized_basis).hexdigest(),
        "embedding_bits": EMBEDDING_BITS,
        "rounding_bits": ROUNDING_BITS,
        "screen": screen(data, reduced, field, relative, base_element),
    })
    if args.check:
        if output != (HERE / "fricke_seed_product_order.json").read_bytes():
            raise SystemExit("Product-order certificate differs from replay.")
    else:
        print(output.decode(), end="")
    if args.export_basis:
        args.export_basis.write_bytes(serialized_basis)


if __name__ == "__main__":
    main()
