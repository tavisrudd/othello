#!/usr/bin/env python3
"""Enclose Bach's 12(log |D|)^2 using only integer and rational arithmetic."""

import json
from fractions import Fraction
from pathlib import Path

TERMS = 32
DECIMALS = 10


def log_near_one(value):
    """Return lower and upper bounds for log(value) when 1 <= value <= 2."""
    assert 1 <= value <= 2
    ratio = (value - 1) / (value + 1)
    lower = 2 * sum(ratio ** (2 * k + 1) / (2 * k + 1) for k in range(TERMS))
    tail = (
        2 * ratio ** (2 * TERMS + 1) / ((2 * TERMS + 1) * (1 - ratio * ratio))
    )
    return lower, lower + tail


def bach_interval(discriminant):
    exponent = discriminant.bit_length() - 1
    normalized = Fraction(discriminant, 2**exponent)
    lower_two, upper_two = log_near_one(Fraction(2))
    lower_near, upper_near = log_near_one(normalized)
    lower = exponent * lower_two + lower_near
    upper = exponent * upper_two + upper_near
    assert 0 < lower < upper
    return 12 * lower**2, 12 * upper**2


def outward_decimal(value, upper):
    scale = 10**DECIMALS
    ticks, remainder = divmod(value.numerator * scale, value.denominator)
    ticks += bool(upper and remainder)
    return f"{ticks // scale}.{ticks % scale:0{DECIMALS}d}"


def main():
    fields = {
        "K (8)": 2**4 * 7**7 * 11**6,
        "M2 (16)": 15623658419554624933710426800128,
        "M3 (24)": 9972480225097177145846869948520988277669888,
        "M (48)": 2**64 * 7**49 * 11**36,
    }
    source = (
        Path(__file__).resolve().parents[3]
        / "papers/sym5-fano-selmer/verification/selmer_descent_rows.json"
    )
    intermediate = json.loads(source.read_text())["intermediate_fields"]
    for label, degree in [("M2 (16)", "16"), ("M3 (24)", "24")]:
        assert fields[label] == abs(int(intermediate[degree]["discriminant"]))

    for label, discriminant in fields.items():
        lower, upper = bach_interval(discriminant)
        floor = lower.numerator // lower.denominator
        assert floor < lower < upper < floor + 1
        low_text = outward_decimal(lower, upper=False)
        high_text = outward_decimal(upper, upper=True)
        assert floor < Fraction(low_text) <= lower < upper <= Fraction(high_text) < floor + 1
        print(f"{label}: {low_text} < 12 log(|D|)^2 < {high_text}; norm <= {floor}")


if __name__ == "__main__":
    main()
