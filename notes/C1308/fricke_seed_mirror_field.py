"""Construct the mirror of the marked field using the complementary character."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

from sage.all import GF, QQ, ZZ, NumberField, PolynomialRing, QuadraticField, matrix, pari, vector

from fricke_cycle_pair import parameter, velu_quotient
from fricke_seed_marked_field import compact_generator
from fricke_seed_product_order import BAD_PRIMES, BASE_DEGREE, canonical_json


HERE = Path(__file__).resolve().parent
PRIME = 349


def local_decomposition(base, absolute, relative, base_roots):
    """Use maximal-order prime decomposition and the prescribed base embedding."""
    z = pari("z")
    absolute_polynomial = pari.Polrev(absolute, "z")
    nf = pari.nfinit([absolute_polynomial, BAD_PRIMES])
    generator = pari.Mod(z, absolute_polynomial)
    degree = int(relative.poldegree())
    coefficients = [pari.Mod(relative.polcoef(i), base).lift() for i in range(degree)]
    compatible = []
    for image in pari.nfisincl(base, nf):
        image = pari.Mod(image, absolute_polynomial)
        if sum(c.subst("z", image)*generator**i for i, c in enumerate(coefficients)) == -generator**degree:
            compatible.append(image)
    assert len(compatible) == 1
    base_image = compatible[0]
    decomposition = {str(root): [] for root in base_roots}
    places = []
    for prime in nf.idealprimedec(PRIME):
        matches = [root for root in base_roots if nf.idealval(base_image-root, prime) > 0]
        assert len(matches) == 1
        decomposition[str(matches[0])].append([int(prime.pr_get_e()), int(prime.pr_get_f())])
        places.append((matches[0], prime))
    for values in decomposition.values():
        values.sort()
    return decomposition, nf, places


def starter(base, arithmetic):
    cubic, quadratic = arithmetic
    relative_x, nf_x, places_x = cubic
    relative_y, nf_y, places_y = quadratic
    target_x = next(i for i, (root, _) in enumerate(places_x) if root == 75)
    target_y = next(i for i, (root, _) in enumerate(places_y) if root == 75)
    finite = GF(PRIME)
    zx = list(nf_x.nf_get_zk())
    zy = list(nf_y.nf_get_zk())
    moduli_x = [nf_x.nfmodprinit(prime) for _, prime in places_x]
    map_x = matrix(finite, [[finite(str(nf_x.nfmodpr(b, modulus))) for b in zx]
                            for modulus in moduli_x])
    assert map_x.rank() == len(places_x)
    target = vector(finite, [finite(49)**(-1) if i == target_x else 0
                             for i in range(len(places_x))])
    coordinates = list(map(int, map_x.solve_right(target)))
    u = sum(c*b for c, b in zip(coordinates, zx))
    assert [finite(str(nf_x.nfmodpr(u, m))) for m in moduli_x] == list(target)
    prime_y = places_y[target_y][1]
    assert prime_y.pr_get_f() == 2
    modulus_y = nf_y.nfmodprinit(prime_y)
    index, residue = next((i, value) for i, b in enumerate(zy)
                          if (value := nf_y.nfmodpr(b, modulus_y))**PRIME != value)
    exponent = (PRIME**2-1)//7
    coefficient = next(c for c in range(1, PRIME)
                       if (value := 1+c*residue) and value**exponent != 1)
    w = coefficient*zy[index]
    seventh_symbol = (1+nf_y.nfmodpr(w, modulus_y))**exponent
    assert seventh_symbol != 1 and seventh_symbol**7 == 1

    def in_tower(value, relative):
        y = pari("y")
        equation = relative.subst("x", y)
        image = value.lift().subst("z", pari.Mod(y, equation))
        return [pari.Mod(image.lift().polcoef(i, "y"), base)
                for i in range(relative.poldegree())]

    x_part = in_tower(u, relative_x)
    y_part = in_tower(w, relative_y)
    values = [49*a*b for b in y_part for a in x_part]
    values[0] += 1
    row = [str(value.lift().polcoef(i, "z"))
           for value in values for i in range(BASE_DEGREE)]
    return {
        "formula": "1+49*u*w",
        "selected_cubic_prime_index_over_349": target_x,
        "selected_quadratic_prime_index_over_349": target_y,
        "base_root": 75,
        "cubic_selector_integral_basis_coefficients": coordinates,
        "quadratic_integer_basis_terms": [[index, coefficient]],
        "nontrivial_seventh_residue_symbol": str(seventh_symbol),
        "tower_row_sha256": sha256(canonical_json(row)).hexdigest(),
    }, row


def verify(data, line_polynomial):
    z, x = map(pari, ("z", "x"))
    base, h, a, _ = pari.polcompositum(pari.Polrev(line_polynomial, "z"), z*z-94, 1)[0]
    assert base == pari.Polrev(data["base_polynomial"], "z")
    assert a*a == 94 and pari.Polrev(line_polynomial, "z").subst("z", h) == 0
    rationals = PolynomialRing(QQ, "z")
    field = NumberField(rationals(base), "zeta")
    seed = QuadraticField(94, "a")
    curve = velu_quotient(parameter(seed.gen()-11)).codomain()
    root_a = field(rationals(a.lift()))
    polynomial_ring = PolynomialRing(field, "x")
    division = polynomial_ring(
        [c[0]+root_a*c[1] for c in curve.division_polynomial(7).monic().list()]
    )
    factors = list(division.factor())
    assert sorted((f.degree(), m) for f, m in factors) == [(3, 1), (21, 1)]
    raw_factor = next(f for f, _ in factors if f.degree() == 3)

    def coefficient(value):
        return pari.Mod(pari.Polrev([pari(v) for v in value.vector()], "z"), base)

    cubic = pari.Polrev([coefficient(v) for v in raw_factor.list()], "x")
    constant, linear = data["quadratic_over_KH"]
    assert not linear
    # If Y^2=-c, then (sqrt(-7)Y)^2=7c.
    twisted = x*x-7*pari.Mod(pari.Polrev([pari(v) for v in constant], "z"), base)

    def encode(relative):
        return [list(map(str, rationals(pari.Mod(relative.polcoef(i), base).lift())))
                for i in range(relative.poldegree())]

    finite = GF(PRIME)
    reduced = PolynomialRing(finite, "T")
    roots = {int(v): int(e) for v, e in reduced(data["base_polynomial"]).roots()}
    assert sum(roots.values()) == BASE_DEGREE
    base_nf = pari.nfinit([base, BAD_PRIMES])
    base_disc = ZZ(base_nf[2])
    assert ZZ(pari.poldisc(base)).valuation(PRIME) == base_disc.valuation(PRIME)
    line_residue = reduced([finite(v) for v in rationals(h.lift()).list()])
    assert {e: {int(line_residue(r)) for r, m in roots.items() if m == e}
            for e in (1, 7)} == {1: {16}, 7: {347}}

    results = {}
    arithmetic = []
    for name, equation, degree in (("cubic", cubic, 3), ("quadratic", twisted, 2)):
        absolute, relative = compact_generator(equation, base)
        assert len(absolute) == BASE_DEGREE*degree+1 and relative.poldegree() == degree
        decomposition, nf, places = local_decomposition(base, absolute, relative, sorted(roots))
        arithmetic.append((relative, nf, places))
        for root, index in roots.items():
            expected = [[index, 2]] if degree == 2 and index == 7 else [[index, 1]]*degree
            assert decomposition[str(root)] == expected
        results[name] = {
            "absolute_polynomial_ascending": absolute,
            "relative_nonleading_coefficients": encode(relative),
            "absolute_prime_e_f_over_base_root_at_349": decomposition,
        }
    starter_result, starter_row = starter(base, arithmetic)
    return {
        "crt_starter": starter_result,
        "base_places_at_349": [{"z": r, "h": int(line_residue(r)), "e": e, "f": 1}
                               for r, e in sorted(roots.items())],
        "raw_marked_line_cubic_nonleading_coefficients": encode(cubic),
        "raw_twisted_quadratic_nonleading_coefficients": encode(twisted),
        "division_factor_degrees_over_KH": [3, 21],
        "models": results,
    }, starter_row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify the adjacent certificate")
    parser.add_argument("--export-starter", type=Path, help="write rational tower coordinates")
    args = parser.parse_args()
    field = (HERE / "fricke_seed_marked_field.json").read_bytes()
    parity = (HERE / "fricke_parity_descent.json").read_bytes()
    line = json.loads(parity)["seed_line_field"]["polynomial_ascending"]
    pari.allocatemem(100_000_000, 900_000_000, silent=True)
    result, starter_row = verify(json.loads(field), line)
    output = canonical_json({
        "schema": 1,
        "marked_field_sha256": sha256(field).hexdigest(),
        "line_field_source_sha256": sha256(parity).hexdigest(),
        "result": result,
    })
    if args.check:
        if output != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Mirror field certificate differs from replay.")
    else:
        print(output.decode(), end="")
    if args.export_starter:
        args.export_starter.write_bytes(canonical_json(starter_row))


if __name__ == "__main__":
    main()
