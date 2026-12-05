"""Combine exact rational endpoints; outward rounding is confined to output."""
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HEIGHT = ROOT.parent / "C1341/stage-b-target-height/certificate.txt"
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
    # An optional sharpening uses the external order-two theorem in Paper B.
    a, b = derivative(control, use_central_vanishing=True)
    narrow = divide((max(a, half_derivative[0]), min(b, half_derivative[1])), omega)
    narrow_ratio = divide(narrow, (center - radius, center + radius))
    narrow_delta = tuple(v / Q0 - 1 for v in narrow_ratio)
    print(json.dumps({
        "kappa": publish(kappa),
        "relative_radius_upper": decimal(relrad, 58, True),
        "q0": str(Q0),
        "kappa_over_R_conditional": publish(ratio, 65),
        "kappa_over_Rq0_minus_one_conditional": publish(discrepancy),
        "relative_discrepancy_upper_conditional": decimal(max(map(abs, discrepancy)), 58, True),
        "q0_in_ratio_enclosure": ratio[0] <= Q0 <= ratio[1],
        "using_paper_b_central_vanishing": {
            "kappa": publish(narrow),
            "relative_radius_upper": decimal((narrow[1]-narrow[0])/(narrow[1]+narrow[0]), 60, True),
            "kappa_over_Rq0_minus_one_conditional": publish(narrow_delta, 62),
            "relative_discrepancy_upper_conditional": decimal(max(map(abs, narrow_delta)), 62, True),
            "q0_in_ratio_enclosure": narrow_ratio[0] <= Q0 <= narrow_ratio[1],
        },
    }, indent=2))


if __name__ == "__main__":
    main(*sys.argv[1:])
