#!/usr/bin/env python3
"""Compare positive rational enclosures with the Stage 4d candidate bands."""

import argparse
from dataclasses import dataclass
from fractions import Fraction
from math import gcd, isqrt


PREFACTOR = Fraction(810, 1331)
DIGITS = {10: 6, 100: 6, 1000: 7}
KAPPA_REFERENCE = Fraction("11.77800487273092113792998774925")


@dataclass(frozen=True)
class Witness:
    x: Fraction
    j5: int
    base_exponent: int


@dataclass(frozen=True)
class Candidate:
    center: Fraction
    exponent: int
    witness: Witness


def power_of_two(exponent):
    if exponent >= 0:
        return Fraction(1 << exponent)
    return Fraction(1, 1 << -exponent)


def octave(value):
    """Return mantissa in [1, 2) and its binary exponent."""
    exponent = value.numerator.bit_length() - value.denominator.bit_length()
    mantissa = value / power_of_two(exponent)
    if mantissa < 1:
        return 2 * mantissa, exponent - 1
    return mantissa, exponent


def octave_floor(value):
    return octave(value)[1]


def octave_ceil(value):
    mantissa, exponent = octave(value)
    return exponent + (mantissa != 1)


def admissible_integer(value):
    if value % 7 == 0:
        return False
    for prime in (2, 5):
        while value % prime == 0:
            value //= prime
    return isqrt(value) ** 2 == value


def candidates(height):
    """Return the reduced x count and exact q mantissas with example witnesses."""
    # For a reduced fraction, the prime valuations away from 2 and 5
    # are even exactly when its numerator and denominator pass separately.
    allowed = [n for n in range(1, height + 1) if admissible_integer(n)]
    witnesses = {}
    count = 0
    for numerator in allowed:
        for denominator in allowed:
            if gcd(numerator, denominator) != 1:
                continue
            count += 1
            x = Fraction(numerator, denominator)
            for j5 in range(3):
                mantissa, exponent = octave(PREFACTOR * x * 5**j5)
                witnesses.setdefault(mantissa, Witness(x, j5, exponent))
    return count, witnesses


def compare(lo, hi, witnesses, digits):
    """Return status, intersecting band count, and one representative center."""
    width = 1 + Fraction(4, 10**digits)
    midpoint = (lo + hi) / 2
    closest = None
    closest_intersecting = None
    containing = None
    intersects = 0
    for mantissa, witness in witnesses.items():
        least = octave_ceil(lo / (width * mantissa))
        greatest = octave_floor(hi * width / mantissa)
        intersects += max(0, greatest - least + 1)

        first_containing = octave_ceil(hi / (width * mantissa))
        last_containing = octave_floor(lo * width / mantissa)
        if first_containing <= last_containing:
            center = mantissa * power_of_two(first_containing)
            containing = Candidate(center, first_containing, witness)

        nearest_below = octave_floor(midpoint / mantissa)
        for exponent in (nearest_below, nearest_below + 1):
            center = mantissa * power_of_two(exponent)
            ratio = max(midpoint / center, center / midpoint)
            choice = (ratio, center, Candidate(center, exponent, witness))
            if closest is None or choice[:2] < closest[:2]:
                closest = choice
        if least <= greatest:
            for neighbor in (nearest_below, nearest_below + 1):
                exponent = min(max(neighbor, least), greatest)
                center = mantissa * power_of_two(exponent)
                ratio = max(midpoint / center, center / midpoint)
                choice = (ratio, center, Candidate(center, exponent, witness))
                if closest_intersecting is None or choice[:2] < closest_intersecting[:2]:
                    closest_intersecting = choice

    if intersects > 1:
        return "AMBIGUOUS", intersects, closest_intersecting[2]
    if containing is not None:
        return "HIT", intersects, containing
    if intersects:
        return "INCONCLUSIVE", intersects, closest_intersecting[2]
    return "MISS", intersects, closest[2]


def print_comparison(lo, hi, witnesses, digits):
    status, intersects, candidate = compare(lo, hi, witnesses, digits)
    center = candidate.center
    witness = candidate.witness
    distance = max(lo - center, center - hi, Fraction(0))
    width = 1 + Fraction(4, 10**digits)
    print(f"{status} q=[{lo}, {hi}] intersecting_bands={intersects}")
    print(f"representative_q={center} band=[{center / width}, {center * width}]")
    print(f"q_distance_to_interval={distance} q_midpoint_over_center={(lo + hi) / (2 * center)}")
    print(f"witness x={witness.x} j5={witness.j5} k2+j2={candidate.exponent - witness.base_exponent}")
    print("Witnesses need not be unique.")
    return status


def rounded_decimal(value, places):
    scale = 10**places
    rounded = round(value * scale)
    units, fractional = divmod(rounded, scale)
    return f"{units}.{fractional:0{places}d}"


def run_controls():
    expected_counts = {10: (29, 13), 100: (147, 29), 1000: (1591, 491)}
    for height, digits in DIGITS.items():
        count, keys = candidates(height)
        print(f"H={height} reduced_x={count} distinct_octave_centers={len(keys)} digits={digits}")
        if (count, len(keys)) != expected_counts[height]:
            raise RuntimeError(f"unexpected candidate counts at H={height}")

    _, keys = candidates(10)
    digits = DIGITS[10]
    width = 1 + Fraction(4, 10**digits)
    center = min(keys)
    just_inside = center * (1 + Fraction(1, 10**digits))
    just_outside = center * (1 + Fraction(5, 10**digits))
    controls = (
        ("nonzero enclosure", center, just_inside, "HIT"),
        ("negative control", just_outside, just_outside, "MISS"),
        ("closed boundary", center * width, center * width, "HIT"),
        ("crosses boundary", just_inside, just_outside, "INCONCLUSIVE"),
        ("multiple centers", Fraction(1), Fraction(2), "AMBIGUOUS"),
    )
    for label, lo, hi, expected in controls:
        print(f"Control {label}")
        actual = print_comparison(lo, hi, keys, digits)
        if actual != expected:
            raise RuntimeError(f"expected {expected}, got {actual}")

    print("H=10 candidate values for R in [1, 2), using the rounded kappa.")
    h10_values = []
    for mantissa in keys:
        exponent = octave_floor(KAPPA_REFERENCE / mantissa)
        q = mantissa * power_of_two(exponent)
        regulator = KAPPA_REFERENCE / q
        if 1 <= regulator < 2:
            h10_values.append((regulator, q))
    for regulator, q in sorted(h10_values):
        print(f"q={q} R~{rounded_decimal(regulator, 12)}")


def parse_positive_fraction(text):
    try:
        value = Fraction(text)
    except (ValueError, ZeroDivisionError):
        raise argparse.ArgumentTypeError(f"invalid rational number {text!r}") from None
    if value <= 0:
        raise argparse.ArgumentTypeError("interval endpoints must be strictly positive")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--q", nargs=2, type=parse_positive_fraction, metavar=("LOW", "HIGH"))
    source.add_argument("--kappa", nargs=2, type=parse_positive_fraction, metavar=("LOW", "HIGH"))
    source.add_argument("--controls", action="store_true")
    parser.add_argument("--reg", "--regulator", nargs=2, type=parse_positive_fraction,
                        metavar=("LOW", "HIGH"))
    parser.add_argument("--height", type=int, choices=DIGITS, default=10)
    args = parser.parse_args()
    if (args.kappa is None) != (args.reg is None):
        parser.error("--kappa and --reg must be given together")
    for bounds in (args.q, args.kappa, args.reg):
        if bounds is not None and bounds[0] > bounds[1]:
            parser.error("LOW must be at most HIGH")
    if args.controls:
        run_controls()
        return
    if args.q is not None:
        lo, hi = args.q
    else:
        lo, hi = args.kappa[0] / args.reg[1], args.kappa[1] / args.reg[0]
    _, keys = candidates(args.height)
    print_comparison(lo, hi, keys, DIGITS[args.height])


if __name__ == "__main__":
    main()
