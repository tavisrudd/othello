"""Certify the complementary central values for the genus character at -231."""

import argparse
from hashlib import sha256
from pathlib import Path

from sage.all import EllipticCurve, QuadraticField, kronecker, pari

from fricke_cycle_pair import parameter, velu_quotient
from fricke_seed_elliptic_derivative import LEVEL, REAL, coefficients, enclosure
from fricke_seed_elliptic_derivative import read_prime_table, upper_bound
from fricke_seed_product_order import canonical_json


HERE = Path(__file__).resolve().parent
LOWER_LEVEL = LEVEL // 77**2
HEEGNER_DISCRIMINANT = -231
CUTOFF = 200_000


def central_sum(values, level, real=REAL):
    """Horner sum at the central point and a geometric Deligne tail."""
    scale = real(level).sqrt()/(2*real.pi())
    q = (-1/scale).exp()
    total = real.zero()
    for n in range(len(values)-1, 0, -1):
        total = q*(total+real(values[n])/n)
    # Each coefficient in either embedding has |a_n| <= d(n)*sqrt(n) <= 2n.
    return 2*total, 4*q**len(values)/(1-q)


def normalization_control():
    curve = EllipticCurve("11a1")
    assert curve.root_number() == 1
    values = [0]+[curve.an(n) for n in range(1, 65)]
    value, tail = central_sum(values, 11)
    pari.set_real_precision(65)
    reference = REAL(str(pari.lfun(pari.lfuncreate(pari(curve)), 1)))
    interval = enclosure(value, tail)
    assert REAL(interval["lower"]) < reference < REAL(interval["upper"])
    return interval


def certificate(prime_table):
    # Hash exactly the same prefix as a direct run of the existing prime generator.
    raw = b"".join(line for line in prime_table.read_bytes().splitlines(keepends=True)
                   if int(line.split(maxsplit=1)[0]) <= CUTOFF)
    _, rows = read_prime_table(raw, CUTOFF)
    field = QuadraticField(94, "a")
    seed = velu_quotient(parameter(field.gen()-11)).codomain()
    natural = seed.quadratic_twist(-7)
    lower = natural.quadratic_twist(77).global_minimal_model()
    complement = lower.quadratic_twist(-3).global_minimal_model()
    assert LOWER_LEVEL == 197360896 and LEVEL == 77**2*LOWER_LEVEL
    assert all(kronecker(HEEGNER_DISCRIMINANT, p) == 1 for p in (2, 47, 349))
    assert kronecker(HEEGNER_DISCRIMINANT, -LOWER_LEVEL) == -1
    traces = {}
    for p in (7, 11):
        place, = field.primes_above(p)
        assert place.residue_class_degree() == 2
        assert lower.has_good_reduction(place) and complement.has_good_reduction(place)
        trace = int(complement.reduction(place).trace_of_frobenius())
        # Inner twist: a_p^2 = a_(p^2) + 2p.
        assert trace == -2*p
        traces[str(p)] = trace
    twisted = []
    for p, a, b in rows:
        chi = int(kronecker(HEEGNER_DISCRIMINANT, p))
        a, b = chi*a, chi*b
        if p <= 193 and p not in (2, 3, 47, 349):
            place = field.primes_above(p)[0]
            trace = int(complement.reduction(place).trace_of_frobenius())
            if place.residue_class_degree() == 1:
                assert not b and a == trace
            else:
                assert not a and 3*b*b == trace+2*p
        twisted.append((p, a, b))
    rational, irrational = coefficients(twisted, CUTOFF, {2, 3, 47, 349})
    level = 9*LOWER_LEVEL
    r, tail = central_sum(rational, level)
    b, _ = central_sum(irrational, level)
    difference = REAL(3).sqrt()*b
    intervals = {name: enclosure(r+sign*difference, tail)
                 for sign, name in [(1, "sqrt3_positive"), (-1, "sqrt3_negative")]}
    assert all(value["excludes_zero"] for value in intervals.values())
    return {"heegner_discriminant": HEEGNER_DISCRIMINANT, "lower_level": LOWER_LEVEL,
            "complementary_level": level, "cutoff": CUTOFF, "prime_count": len(rows),
            "signed_native_prime_prefix_sha256": sha256(raw).hexdigest(),
            "good_traces_at_inert_restored_primes": traces, "central_values": intervals,
            "tail_bound_per_embedding": upper_bound(tail), "control_11a1": normalization_control()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime-table", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = canonical_json(certificate(args.prime_table))
    if args.check:
        assert result == (HERE/"fricke_seed_heegner_value.json").read_bytes()
        print("Verified complementary central values at discriminant -231.")
    else:
        print(result.decode(), end="")
