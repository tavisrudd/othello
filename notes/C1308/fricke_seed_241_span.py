"""Verify the projected product span of short elements targeting the place over 241."""

import argparse
from collections import defaultdict
from hashlib import sha256
from itertools import product
import json
from math import prod
from pathlib import Path

from sage.all import GF, PolynomialRing, ZZ, pari

from fricke_seed_line_isogeny import in_base, marked_data
from fricke_seed_product_order import BAD_PRIMES, canonical_json, supported_discriminant
from fricke_seed_projected_trace import MarkedTrace
from fricke_seed_virtual_screen import exact_norm_trace, remove_prime_support, shared_prime_support


HERE = Path(__file__).resolve().parent
PRIME = 241
OTHER_SPLIT_CANONICAL_PRIME = 939647066822877166132000557586601
ALLOWED_PRIMES = (2, 7, 11, 47, PRIME, OTHER_SPLIT_CANONICAL_PRIME)


def cusp_residues(model):
    base, _, ratio = marked_data()
    assert base == model.base
    t = (2*ratio-1)/(3*ratio+2)
    u = in_base((t**3-8*t*t+5*t+1)/(t*(t-1)))
    nf = pari.nfinit([base, BAD_PRIMES])
    supported_discriminant(nf)
    prime, = [place for place in pari.idealprimedec(nf, PRIME)
              if pari.idealval(nf, u, place) > 0]
    assert prime[3] == 1 and pari.idealval(nf, u, prime) == 1

    finite = GF(PRIME)

    def reduce(value):
        return finite(int(str(pari.nfmodpr(nf, value, prime))))

    cubic = PolynomialRing(finite, "X")([reduce(model.cubic.polcoef(i, "y")) for i in range(4)])
    roots = sorted((int(x), int(y)) for x in cubic.roots(multiplicities=False)
                   for y in reduce(model.y_squared).sqrt(all=True))
    assert len(roots) == 6
    return int(reduce(pari.Mod("z", base))), roots


def candidates(roots):
    labels = set()
    for x, y in roots:
        for power, b, c in product((1, 2), range(-3, 4), range(-3, 4)):
            if not (b or c):
                continue
            # Take the balanced constant that makes alpha vanish at this lift.
            a = (-x**power-y*(b+c*x)+PRIME//2) % PRIME-PRIME//2
            if power == 1 and b == a*c:
                continue
            if sum((a+u**power+v*(b+c*u)) % PRIME == 0 for u, v in roots) == 1:
                labels.add((a, power, b, c))
    return sorted(labels)


def certificate():
    marked_bytes = (HERE / "fricke_seed_marked_field.json").read_bytes()
    model = MarkedTrace(json.loads(marked_bytes))
    z, roots = cusp_residues(model)
    labels = candidates(roots)
    groups = defaultdict(list)
    norm_digest = sha256()
    support = ZZ(prod(ALLOWED_PRIMES))
    x = pari("y")
    for a, power, b, c in labels:
        norm, linear_term = exact_norm_trace(a+x**power, b+c*x, -model.y_squared, 0,
                                           model.cubic)
        residual = remove_prime_support(abs(norm), support*abs(linear_term))
        groups[abs(norm)].append(((a, power, b, c), residual))
        norm_digest.update(canonical_json([(a, power, b, c), str(norm), str(linear_term),
                                           str(residual)]))

    norms = sorted(groups)
    full_support = [remove_prime_support(norm, support) for norm in norms]
    shared_support = shared_prime_support(full_support)
    private_digest = sha256()
    prime_obstructions = 0
    min_bits = None
    for norm, shared in zip(norms, shared_support):
        (label, residual), (conjugate, other_residual) = groups[norm]
        a, power, b, c = label
        assert conjugate == (a, power, -b, -c) and residual == other_residual
        private = remove_prime_support(residual, shared)
        # A non-seventh power has a simple prime of nonzero exponent modulo
        # seven. All other pairs have zero valuation at this rational prime.
        prime_obstructions += int(not private.nth_root(7, truncate_mode=True)[1])
        bits = int(private.nbits())
        min_bits = bits if min_bits is None else min(min_bits, bits)
        private_digest.update(canonical_json([label, str(private)]))

    return {
        "allowed_rational_primes": list(ALLOWED_PRIMES),
        "candidate_count": len(labels),
        "quadratic_conjugate_pair_count": len(groups),
        "cubic_power_choices": [1, 2],
        "odd_coefficient_range_inclusive": [-3, 3],
        "selected_base_residue_z": z,
        "lift_residues_X_Y": roots,
        "rank_lower_bound_modulo_virtual_units": prime_obstructions,
        "product_span_meets_virtual_units_trivially": prime_obstructions == len(groups),
        "minimum_private_simple_cofactor_bits": min_bits,
        "marked_field_sha256": sha256(marked_bytes).hexdigest(),
        "ordered_norm_data_sha256": norm_digest.hexdigest(),
        "ordered_private_cofactors_sha256": private_digest.hexdigest(),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = canonical_json(certificate())
    if args.check:
        if result != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("The 241 span certificate differs from replay")
    else:
        print(result.decode(), end="")
