"""Recompute the determinant ball of Proposition prop:green-heights from the printed entry balls.

The three height balls are read from green/certificates/target.txt, exactly as printed there
and in the proposition. Exact rational interval arithmetic gives an outward ball for
H_AA*H_BB - H_AB^2, which is printed with its centre rounded to 51 decimals and its radius
rounded up to three significant digits.
"""
from fractions import Fraction
from pathlib import Path
import math
import re

HERE = Path(__file__).resolve().parent
BALL = re.compile(r"\[(-?[0-9.]+) \+/- ([0-9.]+)e(-?[0-9]+)\]")


def ball(label):
    for line in (HERE / "green" / "certificates" / "target.txt").read_text().splitlines():
        if line.startswith(label + " ["):
            mid, mant, exp = BALL.search(line).groups()
            return Fraction(mid), Fraction(mant) * Fraction(10) ** int(exp), mid, f"{mant}e{exp}"
    raise KeyError(label)


def interval(entry):
    return entry[0] - entry[1], entry[0] + entry[1]


def mul(x, y):
    products = [a * b for a in x for b in y]
    return min(products), max(products)


def round_up(value, digits=3):
    exponent = math.floor(math.log10(value)) - digits + 1
    scaled = value / Fraction(10) ** exponent
    return math.ceil(scaled), exponent


def main():
    aa, ab, bb = (ball(k) for k in ("AA infinity and total", "AB infinity and total", "BB total"))
    for name, entry in (("H_AA", aa), ("H_AB", ab), ("H_BB", bb)):
        print(f"{name} {entry[2]} +/- {entry[3]}")
    first = mul(interval(aa), interval(bb))
    square = mul(interval(ab), interval(ab))
    low, high = first[0] - square[1], first[1] - square[0]
    assert low > 0
    centre = (low + high) / 2
    printed = Fraction(round(centre * 10**51), 10**51)
    radius = (high - low) / 2 + abs(centre - printed)
    mantissa, exponent = round_up(radius)
    digits = f"{printed.numerator * 10**51 // printed.denominator:d}"
    text = str(mantissa)
    print(f"determinant {digits[:-51]}.{digits[-51:]} +/- {text[0]}.{text[1:]}e{exponent + 2}")
    certified = ball("absolute height determinant")
    bound = Fraction(mantissa) * Fraction(10) ** exponent
    assert abs(certified[0] - printed) <= certified[1] + bound
    print("meets the determinant ball of target.txt")


if __name__ == "__main__":
    main()
