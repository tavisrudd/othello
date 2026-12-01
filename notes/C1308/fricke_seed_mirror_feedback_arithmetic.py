"""Build and screen the exact norm polynomial for the affine mirror family."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

from sage.all import PolynomialRing, ZZ, gcd, pari, prime_range, prod

from fricke_seed_product_order import BAD_PRIMES, BASE_DEGREE, DEGREE, canonical_json
from fricke_seed_projected_trace import MarkedTrace
from fricke_seed_trace_ideal import analyze_cubic
from fricke_seed_virtual_screen import (
    exact_norm_trace, remove_prime_support, shared_prime_support,
)


HERE = Path(__file__).resolve().parent
STEP = 49*349
LAST_PARAMETER = 4095
SMALL_PRIME_BOUND = 100_000
SMALL_WITNESS_COUNT = 32


def affine_norm(data, mirror, starter):
    """Return integer polynomials for the absolute norm and its trace coefficient."""
    base = pari.Polrev(data["base_polynomial"], "z")
    pari("y")
    t = pari.varhigher("t", "z")

    def coefficient(row):
        return pari.Mod(pari.Polrev([pari(value) for value in row], "z"), base)

    models = mirror["result"]["models"]
    cubic = pari.Polrev([coefficient(row) for row in
                        models["cubic"]["relative_nonleading_coefficients"]]+[1], "y")
    constant, linear = map(coefficient, models["quadratic"]["relative_nonleading_coefficients"])
    a, b = [pari.Polrev([coefficient(starter[i:i+BASE_DEGREE])
                         for i in range(offset, offset+3*BASE_DEGREE, BASE_DEGREE)], "y")
            for offset in (0, 3*BASE_DEGREE)]
    shifted = a+STEP*t
    relative = pari.polresultant(cubic, shifted*shifted-linear*shifted*b+constant*b*b, "y")
    assert relative.poldegree(t) == 6
    absolute = pari.polresultant(base, relative.liftall(), "z")
    assert absolute.poldegree(t) == DEGREE
    ring = PolynomialRing(ZZ, "t")
    norm = ring([ZZ(absolute.polcoef(i, t)) for i in range(DEGREE+1)])
    assert norm.leading_coefficient() == STEP**DEGREE
    derivative = norm.derivative()
    trace = ring([ZZ(v/STEP) for v in derivative.list()])
    assert derivative == STEP*trace

    # Replay two values by inversion and the direct tower norm, independently
    # of the polynomial resultant in the affine parameter.
    for parameter in (0, LAST_PARAMETER):
        assert (norm(parameter), trace(parameter)) == exact_norm_trace(
            a+STEP*parameter, b, constant, linear, cubic,
        )
    return norm, trace, (base, a, b, constant, linear)


def obstruction_scan(norm, trace):
    """Use the simple-root test and optionally give small explicit witnesses."""
    bad_product = prod(BAD_PRIMES)
    assert all(p in BAD_PRIMES for p, _ in ZZ(STEP).factor())
    small_primes = prod(prime_range(2, SMALL_PRIME_BOUND+1))
    exceptions, witnesses, evaluations = [], [], []
    used = set()
    min_bits, max_bits = None, 0
    digest = sha256()
    for parameter in range(LAST_PARAMETER+1):
        value, coefficient = norm(parameter), trace(parameter)
        assert value
        # Away from S, the derivative and the linear norm coefficient
        # have exactly the same prime support.
        residual = remove_prime_support(abs(value), bad_product*coefficient)
        evaluations.append((abs(value), residual))
        bits = int(residual.nbits())
        min_bits = bits if min_bits is None else min(bits, min_bits)
        max_bits = max(bits, max_bits)
        if residual.nth_root(7, truncate_mode=True)[1]:
            exceptions.append(parameter)
        digest.update(canonical_json([parameter, str(value), str(coefficient), str(residual)]))
        if parameter >= SMALL_WITNESS_COUNT:
            continue

        small = gcd(residual, small_primes)
        prime = next((p for p, _ in sorted(small.factor()) if p not in used
                      and value.valuation(p) == 1), None)
        if prime is not None:
            used.add(prime)
            assert coefficient % prime
            witnesses.append({
                "parameter": parameter, "prime": int(prime),
                "norm_mod_prime_squared": int(value % (prime*prime)),
                "trace_coefficient_mod_prime": int(coefficient % prime),
            })
    absolute_norms = [value for value, _ in evaluations]
    assert len(set(absolute_norms)) == len(absolute_norms)
    shared = shared_prime_support(absolute_norms)
    private_exceptions = []
    private_bits = []
    private_digest = sha256()
    for parameter, ((_, residual), other_support) in enumerate(zip(evaluations, shared)):
        private = remove_prime_support(residual, other_support)
        private_bits.append(int(private.nbits()))
        if private.nth_root(7, truncate_mode=True)[1]:
            private_exceptions.append(parameter)
        private_digest.update(canonical_json([parameter, str(other_support), str(private)]))

    return {
        "inclusive_search_interval": [0, LAST_PARAMETER],
        "fixed_support_primes": BAD_PRIMES,
        "excluded_count": LAST_PARAMETER+1-len(exceptions),
        "unresolved_parameters": exceptions,
        "non_smooth_parts_bit_range": [min_bits, max_bits],
        "ordered_norm_trace_residual_sha256": digest.hexdigest(),
        "explicit_witness_prime_bound": SMALL_PRIME_BOUND,
        "explicit_witness_parameter_count": SMALL_WITNESS_COUNT,
        "distinct_exponent_one_witnesses": witnesses,
        "joint_private_support": {
            "distinct_absolute_norm_count": len(absolute_norms),
            "private_obstruction_count": len(absolute_norms)-len(private_exceptions),
            "unresolved_parameters": private_exceptions,
            "private_nonseventh_cofactor_bit_range": [min(private_bits), max(private_bits)],
            "ordered_other_support_private_cofactor_sha256": private_digest.hexdigest(),
        },
    }


def check_denominator_trial(data, mirror, arithmetic):
    """Check both faithful cubic orientations after centering the quadratic."""
    base, a, b, constant, linear = arithmetic

    def encode(value):
        poly = pari.Mod(value, base).lift()
        return [str(poly.polcoef(i, "z")) for i in range(BASE_DEGREE)]

    model = MarkedTrace({
        "base_polynomial": data["base_polynomial"],
        "cubic_over_KH": mirror["result"]["models"]["cubic"]["relative_nonleading_coefficients"],
        "quadratic_over_KH": [encode(constant-linear*linear/4), []],
    })
    row = [coefficient for part in (a+STEP-linear*b/2, b)
           for i in range(3) for coefficient in encode(part.polcoef(i, "y"))]
    forward = analyze_cubic(model.base, model.relative_polynomial(row))
    model.orbit_x[1], model.orbit_x[2] = model.orbit_x[2], model.orbit_x[1]
    reverse = analyze_cubic(model.base, model.relative_polynomial(row))
    assert not any(case["denominator_is_seventh_power_outside_s"] for case in (forward, reverse))
    return {"parameter": 1, "cubic_forward": forward, "cubic_reverse": reverse}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("starter", type=Path, help="tower row exported by fricke_seed_mirror_field.py")
    parser.add_argument("--export-polynomial", type=Path, help="write the exact integer polynomial fixture")
    parser.add_argument("--check", action="store_true", help="verify the adjacent certificate")
    args = parser.parse_args()

    mirror_bytes = (HERE / "fricke_seed_mirror_field.json").read_bytes()
    field_bytes = (HERE / "fricke_seed_marked_field.json").read_bytes()
    data, mirror = json.loads(field_bytes), json.loads(mirror_bytes)
    assert mirror["marked_field_sha256"] == sha256(field_bytes).hexdigest()
    starter_bytes = args.starter.read_bytes()
    starter_hash = sha256(starter_bytes).hexdigest()
    assert starter_hash == mirror["result"]["crt_starter"]["tower_row_sha256"]
    starter = json.loads(starter_bytes)
    assert len(starter) == DEGREE

    pari.allocatemem(64_000_000, 750_000_000, silent=True)
    norm, trace, arithmetic = affine_norm(data, mirror, starter)
    fixture = canonical_json({
        "step": STEP,
        "norm_polynomial_ascending": list(map(str, norm.list())),
        "norm_trace_polynomial_ascending": list(map(str, trace.list())),
    })
    certificate = canonical_json({
        "schema": 1, "step": STEP, "starter_tower_row_sha256": starter_hash,
        "marked_field_sha256": sha256(field_bytes).hexdigest(),
        "mirror_field_sha256": sha256(mirror_bytes).hexdigest(),
        "polynomial_fixture_sha256": sha256(fixture).hexdigest(),
        "polynomial_fixture_bytes": len(fixture),
        "norm_polynomial_degree": int(norm.degree()),
        "norm_polynomial_content": int(norm.content()),
        "trace_coefficient_polynomial_content": int(trace.content()),
        "simple_root_screen": obstruction_scan(norm, trace),
        "complete_denominator_cross_check": check_denominator_trial(data, mirror, arithmetic),
    })
    if args.check:
        if certificate != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Mirror affine arithmetic certificate differs from replay.")
    else:
        print(certificate.decode(), end="")
    if args.export_polynomial:
        args.export_polynomial.write_bytes(fixture)


if __name__ == "__main__":
    main()
