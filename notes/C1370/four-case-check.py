"""Verify the registered fractions, Farey neighbors and numerical derivative receipts."""
from decimal import Decimal
from fractions import Fraction
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
BOUND = 10**8


def farey_neighbor(target, sign):
    """Largest denominator <= BOUND with neighbor numerator b satisfying bd-an=sign."""
    a, d = target.as_integer_ratio()
    n = (-sign * pow(a, -1, d)) % d
    n += (BOUND - n) // d * d
    return Fraction((a*n + sign) // d, n)


def case_row(case, label, receipt, minimum_digits):
    directory = HERE / case
    data = json.loads((directory / "comparison.json").read_text())
    matches = data.get("all_registered_matches", data.get("matches"))
    assert data.get("candidate_bound", data.get("cap")) == BOUND
    target, = map(Fraction, matches)
    assert 0 < target.numerator <= BOUND and 1 < target.denominator <= BOUND
    lo, hi = (Fraction(data["q"][key]) for key in ("lower", "upper"))
    assert farey_neighbor(target, -1) < lo <= target <= hi < farey_neighbor(target, 1)
    assert data["minimum_denominator"] == target.denominator

    scale = data.get("square_class_multiplier", data.get("secondary_multiplier"))
    result, = data["secondary_tests"]
    assert Fraction(result["candidate"]) == target
    assert Fraction(result.get("scaled_candidate", result.get("scaled"))) == scale * target
    assert result.get("conditional_square_class", result.get("passes")) is True
    n, d = (scale * target).as_integer_ratio()
    for prime in (2, 3):
        while n % prime == 0:
            n //= prime
        while d % prime == 0:
            d //= prime
    assert n == d == 1

    check = (directory / "check.out").read_text()
    assert "replay=identical" in check and "check=pass" in check
    bounds, = re.findall(r"^derivative order=2 [^\n]+ L=\[([^\]]+)\]$", check, re.M)
    low, high = map(Decimal, bounds.split(","))
    value, = re.findall(r"^Lsecond_at_2 = ([0-9.]+)$", (directory / receipt).read_text(), re.M)
    digits = len(Decimal(value).as_tuple().digits)
    assert digits >= minimum_digits and low <= Decimal(value) <= high
    return f"{label}\t{target}\t{target.denominator}\t{scale}\t{scale*target}\t{digits}"


if __name__ == "__main__":
    print("t\tcandidate\tleast_denominator\tmultiplier\tscaled_candidate\tPARI_digits")
    cases = (("t6", "6", "pari.out", 100), ("t4-3", "4/3", "pari.out", 100),
             ("t2", "2", "pari.out", 100), ("t5-9", "5/9", "pilot.out", 33))
    for case in cases:
        print(case_row(*case))
