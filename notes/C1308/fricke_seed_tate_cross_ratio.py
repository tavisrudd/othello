"""Test marked cubic cross-ratio translates for a fixed Tate-line witness."""

import argparse
from hashlib import sha256
from itertools import product
import json
from math import prod
from pathlib import Path

from sage.all import QQ, ZZ, lcm, pari

from fricke_seed_product_order import BAD_PRIMES, BASE_DEGREE, canonical_json, field_data
from fricke_seed_tate_residue import projected_log, residue_models, values_at_orbit
from fricke_seed_virtual_screen import exact_norm_trace, remove_prime_support, shared_prime_support


HERE = Path(__file__).resolve().parent
EXPONENT_BOUND = 2
MULTIPLIER_BOUND = 8


def orbit_key(i, j, c):
    """Identify a signed monomial up to cubic rotation and quadratic conjugation."""
    return min((i, j, c), (-i-j, i, c), (j, -i-j, c))


def compute(data, line):
    base, (quadratic, cubic), field, *_ = field_data(data)
    assert quadratic.polcoef(1) == 0
    models = residue_models(data, line)
    ring = field["y"]
    polynomial = ring([field(row) for row in data["cubic_over_KH"]] + [1])
    x = ring.quotient(polynomial, "x").gen()
    delta = polynomial.discriminant().sqrt(all=True)[0]
    x1 = (-polynomial[2] - x + delta / polynomial.derivative()(x)) / 2
    x2 = -polynomial[2] - x - x1
    assert len({x, x1, x2}) == 3 and all(polynomial(z) == 0 for z in (x, x1, x2))
    ratio = (x - x1) / (x2 - x)
    assert (x1 - x2) / (x - x1) == -(1 + ratio) / ratio
    orbits = {}
    denominator_support = ZZ(1)
    skipped_denominators = 0
    tate_zero = 0
    tate_nonzero_columns = 0
    candidates = range(-EXPONENT_BOUND, EXPONENT_BOUND + 1)

    for i, j in product(candidates, repeat=2):
        if (i, j) == (0, 0):
            continue
        term = (ratio**i * (1 + ratio)**j).lift()
        coefficients = [entry for k in range(3) for entry in term[k].vector()]
        denominator = lcm(entry.denominator() for entry in coefficients)
        if denominator % 349 == 0:
            skipped_denominators += MULTIPLIER_BOUND
            continue
        denominator_support = lcm(denominator_support, denominator)
        cleared = [ZZ(denominator * entry) for entry in coefficients]
        lifts = [pari.Mod(pari.Polrev(cleared[k:k + BASE_DEGREE], "z"), base)
                 for k in range(0, 3 * BASE_DEGREE, BASE_DEGREE)]
        relative = pari.Polrev(lifts, "y")
        for c in range(1, MULTIPLIER_BOUND + 1):
            linear = denominator * c
            row = cleared + [linear] + [0] * (3 * BASE_DEGREE - 1)
            residue = [projected_log(values_at_orbit(row, model), model) for model in models]
            norm, derivative = exact_norm_trace(
                relative, pari(linear), *[quadratic.polcoef(k) for k in range(2)], cubic
            )
            key = orbit_key(i, j, c)
            normalized = abs(QQ(norm) / denominator**(6 * BASE_DEGREE))
            normalized_derivative = abs(QQ(derivative) / denominator**(6 * BASE_DEGREE - 1))
            entry = (normalized, normalized_derivative, residue != [0, 0])
            if key in orbits:
                assert orbits[key] == entry
            else:
                orbits[key] = entry
            if residue == [0, 0]:
                tate_zero += 1
            else:
                tate_nonzero_columns += 1

    numerators = [entry[0].numerator() for entry in orbits.values()]
    orbit_supports = shared_prime_support(numerators)
    tate_live_orbits = [key for key, entry in orbits.items() if entry[2]]
    tate_unresolved_orbits = []
    for (key, (norm, derivative, tate_nonzero)), shared in zip(orbits.items(), orbit_supports):
        if not tate_nonzero:
            continue
        cofactor = remove_prime_support(
            norm.numerator(), derivative.numerator() * denominator_support * prod(BAD_PRIMES) * shared
        )
        if cofactor.nth_root(7, truncate_mode=True)[1]:
            tate_unresolved_orbits.append(key)
    return {
        "normalized_orbits": len(orbits),
        "nonzero_tate_orbits": len(tate_live_orbits),
        "nonzero_tate_orbits_without_private_obstruction": sorted(tate_unresolved_orbits),
        "exponent_bound": EXPONENT_BOUND,
        "multiplier_bound": MULTIPLIER_BOUND,
        "skipped_denominators": skipped_denominators,
        "tate_zero": tate_zero,
        "tate_nonzero": tate_nonzero_columns,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    marked = (HERE / "fricke_seed_marked_field.json").read_bytes()
    parity = (HERE / "fricke_parity_descent.json").read_bytes()
    line = json.loads(parity)["seed_line_field"]["polynomial_ascending"]
    output = canonical_json({
        "schema": 1,
        "marked_source_sha256": sha256(marked).hexdigest(),
        "parity_source_sha256": sha256(parity).hexdigest(),
        "result": compute(json.loads(marked), line),
    })
    if args.check:
        if output != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Tate cross-ratio certificate differs from replay.")
    else:
        print(output.decode(), end="")


if __name__ == "__main__":
    main()
