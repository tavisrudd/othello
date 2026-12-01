"""Enclose the genus-Heegner Abel–Jacobi coordinates in the normalized newforms.

The enclosed real pair is modulo the period lattice of the optimal quotient,
in the differentials 2*pi*i*g_+(z) dz and 2*pi*i*g_-(z) dz. It does not
identify a period basis or invariant differentials of a Weierstrass model.
"""

import argparse
from functools import lru_cache
from hashlib import sha256
from itertools import product
import json
from math import lcm
from pathlib import Path

from sage.all import ComplexBallField, GF, RealBallField, kronecker

from fricke_seed_elliptic_derivative import coefficients, read_prime_table
from fricke_seed_heegner_geometry import term_count
from fricke_seed_heegner_phases import dyadic_unit_coordinates


CONTROL_CUTOFF = 1_500_000
TAIL_DIGITS = 24
DECIMAL_PLACES = 26
PRECISION = 160
REAL = RealBallField(PRECISION)
COMPLEX = ComplexBallField(PRECISION)
SQRT3 = REAL(3).sqrt()
I = COMPLEX.gen(0)
TWO_PI_I = 2 * REAL.pi() * I
DYADIC_COORDINATES = dyadic_unit_coordinates()
DIRECTORY = Path(__file__).parent


def precise_enclosure(center, radius):
    """Round both endpoints outward at 26 decimal places."""
    scale = 10**DECIMAL_PLACES
    lower = ((center-radius)*scale).lower().floor()
    upper = ((center+radius)*scale).upper().ceil()

    def decimal(value):
        whole, fractional = divmod(abs(int(value)), scale)
        sign = "-" if value < 0 else ""
        return f"{sign}{whole}.{fractional:0{DECIMAL_PLACES}d}"

    return {"lower": decimal(lower), "upper": decimal(upper),
            "excludes_zero": bool(lower > 0 or upper < 0)}


@lru_cache(maxsize=None)
def zeta(order):
    root = (TWO_PI_I/order).exp()
    return [root**j for j in range(order)]


def valuation(n, prime):
    result = 0
    while n % prime == 0:
        n //= prime
        result += 1
    return result


@lru_cache(maxsize=None)
def whittaker_47(inducing_exponent):
    """Evaluate normalized newvectors by Saha's basic identity at k=1."""
    field = GF(47**2, "t")
    generator = field.multiplicative_generator()
    assert int(generator**48) == 5
    logs = {pow(5, j, 47): j for j in range(46)}
    values = [
        zeta(12)[-inducing_exponent*j % 12] * zeta(47)[-int((generator**j).trace()) % 47]
        for j in range(47**2-1)
    ]
    epsilon = [
        -sum((value*zeta(46)[-s*j % 46] for j, value in enumerate(values)),
             COMPLEX.zero())/47
        for s in range(46)
    ]
    gauss = [
        sum((zeta(47)[-a % 47] * zeta(46)[-s*logs[a] % 46] for a in range(1, 47)),
            COMPLEX.zero())/46
        for s in range(46)
    ]
    # All these twists have conductor exponent two, so v_47(n)=0 is required.
    return {
        u: sum((gauss[s]*zeta(46)[s*logs[u] % 46]/epsilon[s] for s in range(46)),
               COMPLEX.zero())
        for u in range(1, 47)
    }


@lru_cache(maxsize=None)
def whittaker_2(inducing_exponent, depth):
    """Return values indexed by v_2(n) and the unit in the Bruhat cell."""
    modulus = 2**depth
    cyclic_order = 2**max(0, depth-2)
    characters = list(product(range(2 if depth >= 2 else 1), range(cyclic_order)))
    logs = {((-1)**s * 5**t) % modulus: (s, t) for s, t in characters}
    order = lcm(12, 2, cyclic_order)
    character_roots = zeta(order)
    values = {}
    max_conductor = max(4, depth)

    for sign, exponent in characters:
        def twist_value(unit):
            s, t = logs[unit % modulus]
            return (order//2*sign*s + order//cyclic_order*exponent*t) % order

        def twisted_inducing_value(a, b):
            omega, delta, wild = DYADIC_COORDINATES[a % 16, b % 16]
            original = (4*omega+6*delta+3*inducing_exponent*wild)*(order//12)
            return (original+twist_value(a*a-a*b+b*b)) % order

        conductor = next(k for k in range(1, max_conductor+1)
                         if all(twisted_inducing_value(a, b) == 0
                                for a in range(1, 2**max_conductor, 2**k)
                                for b in range(0, 2**max_conductor, 2**k)))
        n_valuation = max(8, 2*depth)-2*conductor
        if n_valuation < 0:
            continue
        q = 2**conductor
        trace_roots = zeta(q)
        epsilon = (-1)**conductor * sum(
            (character_roots[-twisted_inducing_value(a, b) % order]
             * trace_roots[-(2*a-b) % q]
             for a, b in product(range(q), repeat=2) if a % 2 or b % 2),
            COMPLEX.zero()) / q
        gauss = sum((zeta(modulus)[-a % modulus] * character_roots[-twist_value(a) % order]
                     for a in logs), COMPLEX.zero()) / len(logs)
        for unit in logs:
            key = n_valuation, unit
            values[key] = values.get(key, COMPLEX.zero()) + gauss*character_roots[twist_value(unit)]/epsilon
    return values


def check_dyadic_symmetry(exponents):
    """Cross-check the two deep cells against their Atkin–Lehner partners."""
    maximum = REAL.zero().upper()
    for exponent, depth in product(exponents, (5, 6)):
        modulus = 2**depth
        complement = 2**(8-depth)
        shallow = whittaker_2(exponent, 8-depth)
        deep = whittaker_2(exponent, depth)
        valuations = {n for n, _ in shallow} | {n for n, _ in deep}
        for n, unit in product(sorted(valuations), range(1, modulus, 2)):
            # The untwisted root is -1 and psi_2(x)=e(-{x}_2).
            expected = -zeta(modulus)[2**n*pow(unit, -1, modulus) % modulus]
            expected *= shallow.get((n, -unit % complement), COMPLEX.zero())
            discrepancy = abs(deep.get((n, unit), COMPLEX.zero())-expected)
            maximum = max(maximum, discrepancy.upper())
    assert maximum < REAL("1e-19").lower()
    return precise_enclosure(REAL.zero(), REAL(maximum))


def chart_parameters(chart):
    a, _, q, d = chart["standard_cusp_matrix"]
    width = chart["width"]
    assert valuation(q, 47) == valuation(q, 349) == 1
    period = q*width//349
    # At 349 the original Bruhat matrix is already upper triangular modulo 349.
    # Its Whittaker factor is the ordinary Steinberg coefficient, with no phase.
    retained_phase = d*pow(349, -1, period) % period
    phases = [zeta(period)[n*retained_phase % period] for n in range(period)]
    depth = valuation(q, 2)
    modulus = 2**depth
    constant_2 = -a*(q*width//2**(max(8, 2*depth)-depth))
    constant_47 = -a*(q*width//47)
    units_2 = {n: constant_2*pow(n, -1, modulus) % modulus
               for n in range(1, modulus, 2)}
    units_47 = {n: constant_47*pow(n, -1, 47) % 47 for n in range(1, 47)}
    return phases, depth, units_2, units_47


def cusp_coefficients(chart, rational, irrational, local_2, local_47):
    """Yield the integrated coefficients at this cusp, by Assing–Corbett 4.1."""
    phases, depth, units_2, units_47 = chart_parameters(chart)
    modulus = 2**depth
    table_2 = [whittaker_2(exponent, depth) for exponent in local_2]
    table_47 = [whittaker_47(exponent) for exponent in local_47]
    supported = {n for table in table_2 for n, _ in table}
    cache = {}
    for n in range(1, len(rational)):
        if n % 47 == 0:
            yield None
            continue
        n_2 = (n & -n).bit_length()-1
        if n_2 not in supported:
            yield None
            continue
        odd = n >> n_2
        n_349 = valuation(odd, 349)
        coprime = odd//349**n_349
        if not (rational[coprime] or irrational[coprime]):
            yield None
            continue
        key = n % len(phases), n_2, odd % modulus, n % 47, n_349
        if key not in cache:
            phase, n_2, unit_2, unit_47, n_349 = key
            multiplier = phases[phase]*(-1)**n_349/349**n_349
            cache[key] = tuple(
                multiplier * w2.get((n_2, units_2[unit_2]), COMPLEX.zero()) * w47[units_47[unit_47]]
                for w2, w47 in zip(table_2, table_47)
            )
        factor_plus, factor_minus = cache[key]
        a, b = rational[coprime], SQRT3*irrational[coprime]
        yield (a+b)/coprime*factor_plus, (a-b)/coprime*factor_minus


def infinity_coefficients(rational, irrational):
    for n, (a, b) in enumerate(zip(rational[1:], irrational[1:]), start=1):
        if not (a or b):
            yield None
            continue
        yield (a+SQRT3*b)/n, (a-SQRT3*b)/n


def integrate(coefficient_pairs, coordinates, cutoff):
    """Evaluate the series in Arb, resetting the powers to bound interval growth."""
    values = [(COMPLEX.zero(), COMPLEX.zero()) for _ in coordinates]
    exponents = [TWO_PI_I*(real+I*imag) for real, imag in coordinates]
    step = [z.exp() for z in exponents]
    power = [COMPLEX.one() for _ in step]
    for n, pair in enumerate(coefficient_pairs, start=1):
        for j, ratio in enumerate(step):
            power[j] = power[j]*ratio if n % 32 else (n*exponents[j]).exp()
        if pair is not None:
            for j, scale in enumerate(power):
                old_plus, old_minus = values[j]
                values[j] = old_plus+pair[0]*scale, old_minus+pair[1]*scale
        if n == cutoff:
            return values
    raise ArithmeticError("The coefficient table ended before the cutoff")


def tail(imaginary_part, cutoff, coefficient_bound):
    decay = (-2*REAL.pi()*imaginary_part).exp()
    return coefficient_bound*decay**(cutoff+1)/(1-decay)


def check_against_infinity(chart, rational, irrational, local_2, local_47):
    """Compare two primitive differences so the cusp constant cancels exactly."""
    a, _, q, d = chart["standard_cusp_matrix"]
    assert chart["width"] == 1 and q == 262448
    z1 = -REAL(d)/q, 1/REAL(q)
    z2 = z1[0]+1/REAL(4*q), z1[1]
    image1 = REAL(a)/q, 1/REAL(q)
    image2 = image1[0]-4/REAL(17*q), 16/REAL(17*q)
    direct = integrate(infinity_coefficients(rational, irrational), [image1, image2], CONTROL_CUTOFF)
    via_cusp = integrate(cusp_coefficients(chart, rational, irrational, local_2, local_47),
                         [z1, z2], CONTROL_CUTOFF)
    four_tails = (sum(tail(imag, CONTROL_CUTOFF, 2) for _, imag in (image1, image2))
                  + sum(tail(imag, CONTROL_CUTOFF, 40) for _, imag in (z1, z2)))
    differences = [abs((direct[0][j]-direct[1][j])-(via_cusp[0][j]-via_cusp[1][j])) for j in range(2)]
    assert all(value.upper() < four_tails.upper() for value in differences)
    return {"matrix": chart["standard_cusp_matrix"], "cutoff": CONTROL_CUTOFF,
            "finite_sum_absolute_discrepancies": [precise_enclosure(d, REAL.zero()) for d in differences],
            "sum_of_four_absolute_tail_bounds": precise_enclosure(four_tails, REAL.zero())}


def certificate(prime_table):
    geometry_raw = (DIRECTORY/"fricke_seed_heegner_geometry.json").read_bytes()
    phases_raw = (DIRECTORY/"fricke_seed_heegner_phases.json").read_bytes()
    charts = json.loads(geometry_raw)["paired_cusp_charts"]
    phases = json.loads(phases_raw)["local_characters"]
    local_2 = phases["2"]["selected_mu_1_plus_4_omega_exponents_mod_4"]
    local_47 = phases["47"]["selected_mu_generator_exponents_mod_12"]
    cutoffs = [term_count(pair["minimum_cusp_weight"], TAIL_DIGITS, 40) for pair in charts]
    prime_cutoff = max(CONTROL_CUTOFF, *cutoffs)
    _, rows = read_prime_table(prime_table, prime_cutoff)
    table_hash = sha256("".join(f"{p} {a} {b}\n" for p, a, b in rows).encode()).hexdigest()
    twisted = [(p, int(kronecker(77, p))*a, int(kronecker(77, p))*b) for p, a, b in rows]
    assert (349, -1, 0) in twisted
    rational, irrational = coefficients(twisted, prime_cutoff, {2, 47, 349})
    dyadic_control = check_dyadic_symmetry(local_2)
    infinity_control = check_against_infinity(charts[0]["chart"], rational, irrational,
                                              local_2, local_47)
    total = [REAL.zero(), REAL.zero()]
    total_tail = REAL.zero()
    summands = []
    for pair, cutoff in zip(charts, cutoffs):
        chart = pair["chart"]
        imaginary = REAL(231).sqrt()/chart["imaginary_part_sqrt231_denominator"]
        numerator, denominator = chart["real_part_mod_one"]
        real = REAL(numerator)/denominator
        value, = integrate(cusp_coefficients(chart, rational, irrational, local_2, local_47),
                           [(real, imaginary)], cutoff)
        one_tail = tail(imaginary, cutoff, 40)
        for j, entry in enumerate(value):
            total[j] += 2*pair["sign"]*entry.real()
        total_tail += 2*one_tail
        summands.append({
            "oriented_class_index": pair["selected_index"], "sign": pair["sign"], "cutoff": cutoff,
            "primitive_positive_negative": [
                {"real": precise_enclosure(z.real(), one_tail),
                 "imaginary": precise_enclosure(z.imag(), one_tail)} for z in value
            ],
        })
    assert total_tail < REAL(10)**(-TAIL_DIGITS)
    return {
        "arb_precision_bits": PRECISION,
        "canonical_signed_prime_prefix_sha256": table_hash,
        "prime_cutoff": prime_cutoff,
        "decimal_places": DECIMAL_PLACES,
        "geometry_sha256": sha256(geometry_raw).hexdigest(),
        "phases_sha256": sha256(phases_raw).hexdigest(),
        "period_convention": "2*pi*i*g(z) dz for each normalized newform; modulo the optimal-quotient periods",
        "real_abel_jacobi_positive_negative": [precise_enclosure(value, total_tail) for value in total],
        "signed_sum_absolute_tail_bound": precise_enclosure(total_tail, REAL.zero()),
        "cusp_primitives": summands,
        "dyadic_atkin_lehner_control": dyadic_control,
        "ordinary_infinity_control": infinity_control,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime-table", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = (json.dumps(certificate(args.prime_table.read_text()),
                         sort_keys=True, separators=(",", ":"))+"\n").encode()
    if args.check:
        if result != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("The Heegner integral certificate differs from replay")
    else:
        print(result.decode(), end="")
