"""Exact comparison of the quotient interval with the reduced-height bands."""
from fractions import Fraction
from math import gcd, isqrt

HEIGHTS = (10, 100, 1000)
KAPPA_BRACKET = (Fraction("11.7780045106"), Fraction("11.7780053908"))
PREFACTOR = Fraction(810, 1331)


def octave(value):
    """Represent a positive rational as its mantissa in [1, 2) times 2**k."""
    k = value.numerator.bit_length() - value.denominator.bit_length()
    mantissa = value / Fraction(2)**k
    return (mantissa, k) if mantissa >= 1 else (2 * mantissa, k - 1)


def admissible(value):
    if value % 7 == 0:
        return False
    for prime in (2, 5):
        while value % prime == 0:
            value //= prime
    return isqrt(value)**2 == value


def cohorts():
    """Retain each center at its first eligible height, with one witness."""
    centers = {}
    counts = []
    for height in HEIGHTS:
        integers = [value for value in range(1, height + 1) if admissible(value)]
        count = 0
        for numerator in integers:
            for denominator in integers:
                if gcd(numerator, denominator) != 1:
                    continue
                count += 1
                x = Fraction(numerator, denominator)
                for j5 in range(3):
                    mantissa, exponent = octave(PREFACTOR * 5**j5 * x)
                    centers.setdefault(mantissa, (height, x, j5, exponent))
        counts.append((count, len(centers)))
    return counts, centers


def check_bands(regulator_low, regulator_high):
    low, high = KAPPA_BRACKET[0] / regulator_high, KAPPA_BRACKET[1] / regulator_low
    counts, centers = cohorts()
    assert counts == [(29, 13), (147, 29), (1591, 491)]
    print(f"quotient interval [{low}, {high}]")
    intersections = []
    for height, (reduced, distinct) in zip(HEIGHTS, counts, strict=True):
        for mantissa, (first_height, x, j5, base_exponent) in centers.items():
            if first_height != height:
                continue
            digits = 7 if height == 1000 else 6
            width = 1 + Fraction(4, 10**digits)
            # An intersecting center lies in [low/width, high*width].
            _, least = octave(low / (width * mantissa))
            _, greatest = octave(high * width / mantissa)
            for exponent in range(least, greatest + 1):
                center = mantissa * Fraction(2)**exponent
                band_low, band_high = center / width, center * width
                if band_low <= high and low <= band_high:
                    intersections.append((center, band_low, band_high, x, j5, exponent - base_exponent))
        if height < 1000:
            assert not intersections
            print(f"height {height} reduced fractions {reduced} centers {distinct} MISS")
            continue
        assert len(intersections) == 1
        center, band_low, band_high, x, j5, shift = intersections[0]
        assert band_low <= low <= high <= band_high
        assert center == Fraction(1, 2**13 * 11**3)
        assert (x, j5, shift) == (Fraction(1, 405), 0, -14)
        print(f"height {height} reduced fractions {reduced} centers {distinct} HIT")
        print(f"unique center {center} band [{band_low}, {band_high}]")
        print(f"witness x={x} j5={j5} k2+j2={shift}")
    return center
