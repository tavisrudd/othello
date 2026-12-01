"""Test the degree-16 denominator ideal of a faithful projected trace."""

from hashlib import sha256

from sage.all import ZZ, pari, prod

from fricke_seed_product_order import (BAD_PRIMES, BASE_DEGREE, canonical_json,
                                      supported_discriminant)


def analyze_cubic(base_polynomial_pari, relative_charpoly_degree3_pari, *, include_smith=False):
    """Test the common denominator of the last two coefficients away from S.

    For a projected trace these coefficients capture its entire negative
    valuation sum over each base prime. The marked field argument shows
    that this sum is divisible by seven exactly when the original projected
    valuations are all divisible by seven.
    """
    base = base_polynomial_pari
    cubic = relative_charpoly_degree3_pari
    if base.poldegree() != BASE_DEGREE or base.polcoef(BASE_DEGREE) != 1:
        raise ValueError("The base polynomial must be monic of degree 16")
    if cubic.poldegree() != 3 or cubic.polcoef(3) != 1:
        raise ValueError("The relative characteristic polynomial must be monic of degree three")

    nf = pari.nfinit([base, BAD_PRIMES])
    supported_discriminant(nf)
    # The two coefficients are e2 and -e3. The sign has no effect on the ideal.
    coefficient_ideal = pari.idealadd(nf, 1, cubic.polcoef(1))
    coefficient_ideal = pari.idealadd(nf, coefficient_ideal, cubic.polcoef(0))
    denominator = pari.idealhnf(nf, pari.idealinv(nf, coefficient_ideal))
    assert pari.denominator(denominator) == 1
    assert pari.idealmul(nf, denominator, coefficient_ideal) == pari.idealhnf(nf, 1)

    smith = [ZZ(value) for value in reversed(pari.matsnf(denominator))]
    assert len(smith) == BASE_DEGREE and all(value > 0 for value in smith)
    assert prod(smith) == pari.idealnorm(nf, denominator)
    # Away from the supported discriminant each prime is unramified. Its
    # ideal exponent occurs among the Smith exponents with multiplicity f.
    outside = []
    for value in smith:
        for prime in BAD_PRIMES:
            value //= prime**value.valuation(prime)
        outside.append(value)
    strings = [str(value) for value in outside]
    result = {
        "s_primes": list(BAD_PRIMES),
        "s_integral": all(value == 1 for value in outside),
        "denominator_is_seventh_power_outside_s": all(
            value.nth_root(7, truncate_mode=True)[1] for value in outside
        ),
        "smith_outside_s_bits": [int(value.nbits()) for value in outside],
        "smith_outside_s_sha256": sha256(canonical_json(strings)).hexdigest(),
    }
    if include_smith:
        result["smith_outside_s"] = strings
    return result
