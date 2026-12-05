"""Combine exact rational endpoints; outward rounding is confined to output."""
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HEIGHT = ROOT.parent / "green/certificates/target.txt"
Q0 = Fraction(1, 2**13 * 11**3)


def derivative(path, *, use_central_vanishing=False):
    certificate = json.loads(Path(path).read_text())
    denominator = 10 ** certificate["denominator_power_of_ten"]
    key = "uncompleted_quadratic"
    if use_central_vanishing:
        key = "completed_quadratic"
        denominator *= 2  # If L(3)=0, then L''(3)/2 = [z^2]Phi / G(0).
    return tuple(Fraction(int(i), denominator) for i in certificate[key])


def divide(x, y):
    assert 0 < x[0] <= x[1] and 0 < y[0] <= y[1]
    return (x[0] / y[1], x[1] / y[0])


def decimal(value, digits, upper):
    scale = 10**digits
    value *= scale
    n = -(-value.numerator // value.denominator) if upper else value.numerator // value.denominator
    whole, fraction = divmod(abs(n), scale)
    return ("-" if n < 0 else "") + f"{whole}.{fraction:0{digits}d}"


def publish(interval, digits=58):
    return [decimal(endpoint, digits, upper) for upper, endpoint in enumerate(interval)]


def check_summary(kappa, signed, bound, radius_places, signed_places, ratio=None):
    published = publish(kappa)
    lo, hi = map(Fraction, published)
    radius = decimal((hi - lo) / (hi + lo), radius_places, True)
    signed_published = publish(signed, signed_places)
    signed_lo, signed_hi = map(Fraction, signed_published)
    discrepancy_upper = decimal(max(abs(signed_lo), abs(signed_hi)), signed_places, True)
    assert Fraction(radius) < bound
    assert Fraction(discrepancy_upper) < bound
    assert signed_lo <= 0 <= signed_hi
    height_comparison = {
        "kappa_over_Rq0_minus_one": signed_published,
        "relative_discrepancy_upper": discrepancy_upper,
        "q0_in_ratio_enclosure": signed[0] <= 0 <= signed[1],
    }
    if ratio is not None:
        height_comparison["kappa_over_R"] = publish(ratio, 65)
    return {
        "kappa": published,
        "relative_radius_upper": radius,
        "height_comparison": height_comparison,
    }


def main(primary, control):
    lo, hi = derivative(primary)
    a, b = derivative(control)
    assert lo <= b and a <= hi, "analytic enclosures are disjoint"
    half_derivative = max(lo, a), min(hi, b)
    period = json.loads((ROOT / "period/period-110.json").read_text())
    omega = tuple(map(Fraction, period["intervals"]["Omega"]))
    kappa = divide(half_derivative, omega)
    relrad = (kappa[1] - kappa[0]) / (kappa[0] + kappa[1])
    assert 0 < relrad < Fraction(1, 10**30)

    match = re.search(r"^absolute height determinant \[([\d.]+) \+/- ([\d.e+-]+)\]$",
                      HEIGHT.read_text(), flags=re.MULTILINE)
    if not match:
        raise ValueError("expected the full printed regulator ball")
    center, radius = map(Fraction, match.groups())
    ratio = divide(kappa, (center - radius, center + radius))
    discrepancy = tuple(v / Q0 - 1 for v in ratio)
    # The sharpening uses central vanishing from the companion paper.
    a, b = derivative(control, use_central_vanishing=True)
    narrow = divide((max(a, half_derivative[0]), min(b, half_derivative[1])), omega)
    narrow_ratio = divide(narrow, (center - radius, center + radius))
    narrow_delta = tuple(v / Q0 - 1 for v in narrow_ratio)
    print(json.dumps({
        "q0": str(Q0),
        "regulator_input": "green/certificates/target.txt",
        **check_summary(kappa, discrepancy, Fraction("5.08e-45"), 58, 58, ratio),
        "using_central_vanishing": check_summary(
            narrow, narrow_delta, Fraction("3.21e-49"), 60, 62
        ),
    }, indent=2))


if __name__ == "__main__":
    main(*sys.argv[1:])
