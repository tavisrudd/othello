"""Use split cubic and inert quadratic places to restrict torsion unit monomials.

At the ramified octic line, the cubic splits and the quadratic is
unramified inert. The resulting divisor constraints apply to arbitrary
integer exponents, independently of the finite scalar residue test.
"""

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

from sage.all import GF, QQ, QuadraticField, PolynomialRing, divisors, pari

from fricke_cycle_pair import parameter, velu_quotient
from fricke_seed_product_order import BAD_PRIMES, BASE_DEGREE, canonical_json
from fricke_seed_trace_support import lower_polygon


HERE = Path(__file__).resolve().parent
PERIODS = (240, 360, 28)


def residue_places(base, cubic, radicand, sqrt94, curve):
    """Construct simple degree-one places of the raw cubic at useful primes."""
    rational_ring = PolynomialRing(QQ, "z")
    primes = sorted({int(d+1) for period in PERIODS for d in divisors(period)
                     if (d+1).is_prime()}-set(BAD_PRIMES))
    results = {}
    for prime in primes:
        finite = GF(prime)
        ring = PolynomialRing(finite, "T")

        def reduce(element):
            polynomial = rational_ring(pari.Mod(element, base).lift())
            return ring([finite(value) for value in polynomial.list()])

        try:
            coefficients = [reduce(cubic.polcoef(i, "y")) for i in range(3)]
            d = reduce(radicand)
            a = reduce(sqrt94)
            a4, a6 = [[finite(QQ(coefficient[i])) for i in range(2)]
                      for coefficient in (curve.a4(), curve.a6())]
        except (TypeError, ValueError, ZeroDivisionError):
            continue
        places = []
        for z, multiplicity in ring(rational_ring(base).list()).roots():
            if multiplicity != 1 or not d(z):
                continue
            a_value = a(z)
            a4_value = a4[0]+a4[1]*a_value
            a6_value = a6[0]+a6[1]*a_value
            reduced = ring([coefficient(z) for coefficient in coefficients]+[1])

            def double(x):
                y_square = x**3+a4_value*x+a6_value
                if not y_square:
                    raise ZeroDivisionError
                return (3*x*x+a4_value)**2/(4*y_square)-2*x

            for x, degree in reduced.roots():
                if degree != 1:
                    continue
                try:
                    twice = double(x)
                    four = double(twice)
                    assert len({x, twice, four}) == 3 and double(four) == x
                    ratio = (x-twice)/(twice-four)
                except ZeroDivisionError:
                    continue
                places.append(list(map(int, (z, x, ratio, 1+ratio, d(z)))))
        if places:
            results[prime] = sorted(places)
    return primes, results


def residue_witness(c, i, j, places):
    for prime, anchors in places.items():
        coefficient = int(c.numerator())*pow(int(c.denominator()), -1, prime) % prime
        for z, x, ratio, companion, d in anchors:
            b = coefficient*pow(ratio, i, prime)*pow(companion, j, prime) % prime
            tested = (1-b)*pow(d, -1, prime) % prime
            if pow(tested, (prime-1)//2, prime) == prime-1:
                return {"prime": prime, "z": z, "X": x, "radicand": d,
                        "tested_nonsquare": tested}
    return None


def scalar_tests(multipliers, places):
    """Only unit scalars at 349 need a remaining square-class check."""
    outcomes = []
    for c in multipliers:
        valuation = 7*int(c.valuation(349))
        if valuation > 0 or valuation % 2:
            outcomes.append({"scalar": str(c), "valuation_at_349": valuation,
                             "excluded_by_349": True})
            continue
        assert valuation == 0
        if c == 1:
            outcomes.append({"scalar": str(c), "only_solution_exponents": [0, 0]})
            continue
        witness = residue_witness(c, 0, 0, places)
        assert witness is not None
        outcomes.append({"scalar": str(c), "nontrivial_scalar_excluded": witness})
    return outcomes


def test_layer(places, denominator_exponent, pairs):
    primes = [p for p in BAD_PRIMES if p != 349]
    assert all(pow(p, 174, 349) == 348 for p in primes)
    summary = []
    for prime in primes:
        for scale in (QQ(prime), 1/QQ(prime)):
            for sign in (1, -1):
                c = sign*scale/QQ(349)**denominator_exponent
                assert c.valuation(349) == -denominator_exponent
                counts = Counter()
                survivors = []
                for i, j in pairs:
                    witness = residue_witness(c, i, j, places)
                    if witness is not None:
                        counts[witness["prime"]] += 1
                    else:
                        survivors.append((i, j))
                assert sum(counts.values())+len(survivors) == len(pairs)
                summary.append({
                    "scalar": str(c),
                    "first_residue_obstruction_counts": dict(counts),
                    "survivors_after_residue_checks": survivors,
                })
    return {
        "denominator_exponent": denominator_exponent,
        "pair_count_per_scalar": len(pairs), "total_pair_count": len(pairs)*len(summary),
        "scalars": summary,
    }


def next_scalar_layer(places):
    """Test the original one-place bound on the first denominator layer."""
    # v(r), v(1+r) have joint rows (-1,-1), (0,1), and (1,0).
    pairs = [(i, j) for i in range(-28, 15, 2) for j in range(-28, 15, 2) if i+j >= -14]
    assert len(pairs) == 253
    result = test_layer(places, 2, pairs)
    result["pair_bounds"] = {"i": [-28, 14], "j": [-28, 14], "minimum_i_plus_j": -14,
                             "both_even": True}
    return result


def two_place_layers(places):
    """Use the stronger second-place bound, with equality for detection."""
    results = []
    for d, boundary, expected in ((2, False, 28), (6, True, 63)):
        # At z=278 the three valuations are -7d+3i, -7d+3j, -7d-3(i+j).
        limit = 2*(7*d//6)
        pairs = []
        for i in range(-2*limit, limit+1, 2):
            for j in range(-2*limit, limit+1, 2):
                m = max(-i-j, i, j)
                if 3*m <= 7*d and (not boundary or 3*m == 7*d):
                    pairs.append((i, j))
        assert len(pairs) == expected
        result = test_layer(places, d, pairs)
        result["require_boundary_at_278"] = boundary
        results.append(result)
    return results


def check_349(base, cubic, radicand, sqrt94, curve):
    """Eliminate the remaining classes using a split cubic and inert quadratic."""
    z, y = map(pari, ("z", "y"))
    integer_ring = pari.nfinit([base, BAD_PRIMES])
    primes = list(integer_ring.idealprimedec(349))
    assert pow(348, 174, 349) == 1

    def a(value):
        return pari(value[0])+sqrt94*pari(value[1])

    a4, a6 = a(curve.a4()), a(curve.a6())

    def double(x):
        return (3*x*x+a4)**2/(4*(x**3+a4*x+a6))-2*x

    x = pari.Mod(y, cubic)
    twice = double(x)
    four = double(twice)
    assert double(four) == x
    assert cubic.subst("y", twice) == cubic.subst("y", four) == 0
    ratio = (x-twice)/(twice-four)
    assert (twice-four)/(four-x) == -1/(1+ratio)
    assert pari.norm(ratio) == 1 and pari.norm(1+ratio) == -1
    charpoly = ratio.charpoly("x")
    results = []
    for base_root, step in ((75, 1), (278, 3)):
        prime, = [q for q in primes if integer_ring.idealval(z-base_root, q) > 0]
        assert (prime.pr_get_e(), prime.pr_get_f()) == (7, 1)
        uniformizer = integer_ring.nfbasistoalg(integer_ring.idealappr(prime))
        v_d = int(integer_ring.idealval(radicand, prime))
        assert v_d % 2 == 0
        leading = integer_ring.nfmodpr(
            radicand/uniformizer**v_d, integer_ring.nfmodprinit(prime)
        )
        assert leading**174 == 348
        valuations = [int(integer_ring.idealval(charpoly.polcoef(i), prime)) for i in range(4)]
        slopes = lower_polygon(list(enumerate(valuations)))
        assert sorted(slopes) == [-step, 0, step]

        # The sum-zero valuation vector is independent of either rotation
        # over the rationals and modulo two.
        ratio_values = sorted(-int(slope) for slope in slopes)
        reduced = [value % 2 for value in ratio_values]
        assert reduced == [1, 0, 1] and reduced[1:]+reduced[:1] != reduced
        results.append({
            "base_root": base_root, "base_ramification_index": 7, "base_residue_degree": 1,
            "quadratic_radicand_valuation": v_d, "quadratic_radicand_unit_square_symbol": -1,
            "ratio_characteristic_coefficient_valuations": valuations,
            "ratio_valuation_multiset": ratio_values,
            "ratio_and_companion_relative_norms": [1, -1],
            "minus_one_square_in_residue_field": True,
            "quadratic_inert_at_all_three_cubic_places": True,
        })
    return results


def compute(data, mirror, line):
    z = pari("z")
    base, _, sqrt94, _ = pari.polcompositum(pari.Polrev(line, "z"), z*z-94, 1)[0]
    assert base == pari.Polrev(data["base_polynomial"], "z")
    assert sqrt94*sqrt94 == 94

    def coefficient(row):
        return pari.Mod(pari.Polrev([pari(v) for v in row], "z"), base)

    result = mirror["result"]
    cubic = pari.Polrev([coefficient(row) for row in
                        result["raw_marked_line_cubic_nonleading_coefficients"]]+[1], "y")
    constant, linear = map(coefficient, result["raw_twisted_quadratic_nonleading_coefficients"])
    assert not linear
    radicand = -constant
    for base_root in ("75", "278"):
        assert result["models"]["cubic"]["absolute_prime_e_f_over_base_root_at_349"][base_root] == [[7, 1]]*3
        assert result["models"]["quadratic"]["absolute_prime_e_f_over_base_root_at_349"][base_root] == [[7, 2]]
    seed = QuadraticField(94, "a")
    curve = velu_quotient(parameter(seed.gen()-11)).codomain()

    primes, places = residue_places(base, cubic, radicand, sqrt94, curve)
    scalars = [QQ(1)]+[q for p in BAD_PRIMES for q in (QQ(p), 1/QQ(p))]
    multipliers = [sign*q for q in scalars for sign in (1, -1)]
    first, second = check_349(base, cubic, radicand, sqrt94, curve)
    return {
        "degree_one_prime_candidates": primes,
        "usable_places_p_z_X_r_one_plus_r_D": places,
        "selected_scalar_families": list(map(str, multipliers)),
        "closing_test_at_349": first,
        "second_marked_place_at_349": second,
        "scalar_residue_checks_after_349": scalar_tests(multipliers, places),
        "next_scalar_layer": next_scalar_layer(places),
        "two_place_layers": two_place_layers(places),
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
        "schema": 1,
        "marked_field_sha256": sha256(marked).hexdigest(),
        "mirror_field_sha256": sha256(mirror).hexdigest(),
        "line_field_source_sha256": sha256(parity).hexdigest(),
        "result": compute(json.loads(marked), mirror_data, line),
    })
    if args.check:
        if output != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Mirror unit exponent sieve differs from replay.")
    else:
        print(output.decode(), end="")


if __name__ == "__main__":
    main()
