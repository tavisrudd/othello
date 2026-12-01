"""Build and screen the mirror field for primitive units."""

import argparse
from hashlib import sha256
from itertools import combinations
from math import gcd, prod
import json
from pathlib import Path

from sage.all import QQ, ZZ, pari

from fricke_seed_product_order import (BAD_PRIMES, BASE_DEGREE, DEGREE, canonical_json,
                                      candidates, field_data, product_order,
                                      reduce_order, screen, supported_discriminant,
                                      verify_discriminant)
from fricke_seed_projected_trace import MarkedTrace
from fricke_seed_maximal_order import saturation


HERE = Path(__file__).resolve().parent


def mirror_data():
    marked_bytes = (HERE / "fricke_seed_marked_field.json").read_bytes()
    marked = json.loads(marked_bytes)
    mirror = json.loads((HERE / "fricke_seed_mirror_field.json").read_bytes())
    assert sha256(marked_bytes).hexdigest() == mirror["marked_field_sha256"]
    models = mirror["result"]["models"]
    return {
        "base_polynomial": marked["base_polynomial"],
        "quadratic_over_KH": models["quadratic"]["relative_nonleading_coefficients"],
        "cubic_over_KH": models["cubic"]["relative_nonleading_coefficients"],
        "quartic_over_octic_absolute": models["quadratic"]["absolute_polynomial_ascending"],
        "cubic_over_KH_absolute": models["cubic"]["absolute_polynomial_ascending"],
    }


def absolute_polynomial(base, relative):
    quadratic, cubic = relative
    # Form the polynomial of X+Y first over L, then take its norm to Q.
    relative_sum = pari.polresultant(cubic, quadratic.subst("y", pari("x") - pari("y")), "y")
    absolute = pari.polresultant(base, relative_sum.liftall(), "z")
    assert absolute.poldegree() == DEGREE and absolute.polcoef(DEGREE) == 1
    assert pari.polisirreducible(absolute)
    return absolute


def exact_projection_screen(data, base, relative, reduced, base_element):
    """Reject primitive divisor support and test any remaining exact traces."""
    quadratic, cubic = relative
    constant = quadratic.polcoef(0)
    linear = quadratic.polcoef(1)
    centered_data = dict(data)
    radicand = (constant - linear**2/4).lift()
    centered_data["quadratic_over_KH"] = [
        [str(radicand.polcoef(i, "z")) for i in range(BASE_DEGREE)], []
    ]
    model = MarkedTrace(centered_data)
    base_nf = pari.nfinit([base, BAD_PRIMES])
    supported_discriminant(base_nf)
    bad_support = prod(BAD_PRIMES)
    rows = [tuple(base_element(row[i:i+BASE_DEGREE]) for i in range(0, DEGREE, BASE_DEGREE))
            for row in reduced]
    count = 0
    rejected = 0
    rejected_mod_seven = 0
    fallback = 0
    supported = []
    for terms in candidates():
        row = [sum(sign*rows[i][j] for i, sign in terms) for j in range(6)]
        if not any(row[i]*row[j+3] != row[j]*row[i+3] for i,j in combinations(range(3), 2)):
            continue
        count += 1
        a, b = pari.Polrev(row[:3], "y"), pari.Polrev(row[3:], "y")
        norm_quadratic = pari.Mod(a*a-linear*a*b+constant*b*b, cubic)
        norm = int(ZZ(pari.norm(pari.norm(norm_quadratic))))
        cofactor = abs(norm)
        tr_inverse = pari.trace(pari.trace(pari.Mod(2*a-linear*b, cubic) / norm_quadratic))
        derivative = int(ZZ(norm * tr_inverse))
        # A prime outside this support is an unramified simple zero of the
        # characteristic polynomial and picks out one degree-one prime.
        support = bad_support * abs(derivative)
        divisor = gcd(cofactor, support)
        while divisor > 1:
            cofactor //= divisor
            divisor = gcd(cofactor, divisor)
        if cofactor > 1:
            rejected += 1
            # Each surviving norm exponent equals the exponent at its unique
            # degree-one prime, and projection has identity coefficient −1.
            _, is_seventh_power = ZZ(cofactor).nth_root(7, truncate_mode=True)
            rejected_mod_seven += int(not is_seventh_power)
            continue
        fallback += 1
        centered = [row[i] - linear*row[i+3]/2 for i in range(3)] + row[3:]
        tower = [QQ(c.lift().polcoef(i, "z")) for c in centered for i in range(BASE_DEGREE)]
        trace = model.relative_polynomial(tower)
        if all(pari.denominator(pari.nfalgtobasis(base_nf, trace.polcoef(i))) == 1
               for i in (0, 1)):
            supported.append({"basis_terms": terms, "centered_tower_coordinates": list(map(str, tower))})
    return {"rank_two_tensor_count": count, "rejected_by_simple_prime": rejected,
            "rejected_mod_seven_by_simple_prime": rejected_mod_seven,
            "exact_trace_fallback_count": fallback, "primitive_units": supported}


def certificate(project, maximal):
    data = mirror_data()
    base, relative, field, orders, discs, base_element = field_data(data)
    full = absolute_polynomial(base, relative)
    coefficients = [str(full.polcoef(i)) for i in range(DEGREE+1)]
    result = {
        "absolute_polynomial_sha256": sha256(canonical_json(coefficients)).hexdigest(),
        "absolute_polynomial_max_coefficient_bits": max(abs(int(v)).bit_length() for v in coefficients),
    }
    order = product_order(orders)
    disc, common = verify_discriminant(order, base, relative, discs)
    result["product_order_discriminant"] = str(disc)
    result["common_relative_discriminant_primes"] = common
    if maximal:
        reduced, result["maximal_order"] = saturation(data)
    else:
        reduced = reduce_order(data, order)
    if project:
        result["primitive_projection_screen"] = exact_projection_screen(data, base, relative, reduced, base_element)
    elif not maximal:
        result["search"] = screen(data, reduced, field, relative, base_element)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--primitive-screen", action="store_true", help="test product-order projected units exactly")
    mode.add_argument("--maximal", action="store_true", help="screen the saturated maximal order")
    args = parser.parse_args()
    pari.allocatemem(100_000_000, 600_000_000, silent=True)
    print(canonical_json(certificate(args.primitive_screen, args.maximal)).decode(), end="")
