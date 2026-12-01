"""Test a relative norm equation with marked torsion S-unit right-hand sides."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

from sage.all import NumberField, PolynomialRing, QQ, QuadraticField, ZZ, pari

from fricke_cycle_pair import parameter, velu_quotient
from fricke_seed_product_order import BAD_PRIMES, canonical_json


HERE = Path(__file__).resolve().parent
EXPONENT_BOUND = 3


def certify_s_unit(value):
    """Use monic rational minimal polynomials for an element and its inverse."""
    signatures = []
    for element in (value, 1/value):
        polynomial = element.absolute_minpoly()
        rows = polynomial.list()
        assert polynomial.is_monic()
        for coefficient in rows:
            denominator = ZZ(coefficient.denominator())
            for prime in BAD_PRIMES:
                denominator //= prime**denominator.valuation(prime)
            assert denominator == 1
        signatures.append({
            "degree": int(polynomial.degree()),
            "polynomial_sha256": sha256(canonical_json(list(map(str, rows)))).hexdigest(),
        })
    return signatures


def compute(marked, mirror, line):
    mirror = mirror["result"]
    z = pari("z")
    base, _, a, _ = pari.polcompositum(pari.Polrev(line, "z"), z*z-94, 1)[0]
    assert base == pari.Polrev(marked["base_polynomial"], "z")
    rationals = PolynomialRing(QQ, "z")
    field = NumberField(rationals(base), "zeta")
    polys = PolynomialRing(field, "T")

    def read_element(row):
        return field([QQ(v) for v in row]) if row else field.zero()

    cubic = polys([read_element(row) for row in
                   mirror["raw_marked_line_cubic_nonleading_coefficients"]]+[1])
    cubic_field = field.extension(cubic, "xP")
    x = cubic_field.gen()
    root_a = cubic_field(field(rationals(a.lift())))
    seed = QuadraticField(94, "a")
    curve = velu_quotient(parameter(seed.gen()-11)).codomain()

    def transport(value):
        return cubic_field(value[0]+root_a*value[1])

    a4, a6 = map(transport, (curve.a4(), curve.a6()))

    def weierstrass(value):
        return value**3+a4*value+a6

    def double(value):
        return (3*value**2+a4)**2/(4*weierstrass(value))-2*value

    twice = double(x)
    four = double(twice)
    assert double(four) == x
    assert len({x, twice, four}) == 3
    assert cubic(twice) == cubic(four) == 0
    ratio = (x-twice)/(twice-four)
    companion = 1+ratio
    assert (twice-four)/(four-x) == -1/companion
    witnesses = {"r": certify_s_unit(ratio), "one_plus_r": certify_s_unit(companion)}

    constant, linear = map(read_element, mirror["raw_twisted_quadratic_nonleading_coefficients"])
    assert not linear
    radicand = -cubic_field(constant)
    assert (radicand/(-7*weierstrass(x))).is_square()

    exponents = range(-EXPONENT_BOUND, EXPONENT_BOUND+1)
    powers_r = {i: ratio**i for i in exponents}
    powers_companion = {j: companion**j for j in exponents}
    scalars = [QQ(1)]+[q for p in BAD_PRIMES for q in (QQ(p), 1/QQ(p))]
    count = 0
    base_values = 0
    norm_squares = []
    global_squares = []
    digest = sha256()
    for i in exponents:
        for j in exponents:
            if i == j == 0:
                continue
            monomial = powers_r[i]*powers_companion[j]
            for scalar in scalars:
                for sign in (1, -1):
                    key = (i, j, str(scalar), sign)
                    count += 1
                    b = sign*scalar*monomial
                    in_base = all(not entry for entry in b.list()[1:])
                    base_values += int(in_base)
                    value = (1-b)/radicand
                    assert value
                    norm = value.absolute_norm()
                    digest.update(canonical_json([key, str(norm), in_base]))
                    if norm.is_square():
                        norm_squares.append(key)
                        if value.is_square():
                            square_root = value.sqrt()
                            assert 1-radicand*square_root**2 == b
                            global_squares.append({"monomial": key, "outside_base": not in_base})
    return {
        "marked_coordinate_ratio_s_unit_certificates": witnesses,
        "exponent_interval": [-EXPONENT_BOUND, EXPONENT_BOUND],
        "positive_scalar_multipliers": list(map(str, scalars)),
        "monomial_tuple_count": count,
        "base_field_rhs_count": base_values,
        "norm_square_tuples": norm_squares,
        "square_in_cubic_field": global_squares,
        "ordered_monomial_rational_norm_checks_sha256": digest.hexdigest(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify the adjacent certificate")
    args = parser.parse_args()
    marked = (HERE / "fricke_seed_marked_field.json").read_bytes()
    mirror = (HERE / "fricke_seed_mirror_field.json").read_bytes()
    parity = (HERE / "fricke_parity_descent.json").read_bytes()
    mirror_data = json.loads(mirror)
    assert mirror_data["marked_field_sha256"] == sha256(marked).hexdigest()
    assert mirror_data["line_field_source_sha256"] == sha256(parity).hexdigest()
    line = json.loads(parity)["seed_line_field"]["polynomial_ascending"]
    pari.allocatemem(64_000_000, 700_000_000, silent=True)
    output = canonical_json({
        "schema": 1, "fixed_support_primes": BAD_PRIMES,
        "marked_field_sha256": sha256(marked).hexdigest(),
        "mirror_field_sha256": sha256(mirror).hexdigest(),
        "line_field_source_sha256": sha256(parity).hexdigest(),
        "result": compute(json.loads(marked), mirror_data, line),
    })
    if args.check:
        if output != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Mirror unit-equation certificate differs from replay.")
    else:
        print(output.decode(), end="")


if __name__ == "__main__":
    main()
