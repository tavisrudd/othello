"""Apply the frame corrections and compare the total height determinant."""
from fractions import Fraction
import json
from pathlib import Path

from flint import arb, ctx

from recognition import check_bands

CERTIFICATES = Path(__file__).resolve().parent / "certificates"
FINITE_BB = Fraction(496, 45)
CUSP_EXPONENT = 537477120


def field(certificate, label):
    matches = [
        line.removeprefix(label).strip()
        for line in (CERTIFICATES / certificate).read_text().splitlines()
        if line.startswith(label)
    ]
    assert len(matches) == 1, (certificate, label)
    return matches[0]


def frame_exponents():
    cusp_error = arb(field("diagonal.txt", "absolute upper "))
    assert cusp_error.abs_upper() < arb("1e-124")
    assert CUSP_EXPONENT == 7680 * 69984
    assert int(field("cusp-bound.txt", "Per-prime valuation bound: ")) == 2**184

    cup = json.loads((CERTIFICATES / "rigid-cup.json").read_text())["positive"]
    assert int(cup["branch"]) == 1 and int(cup["modulus"]) == 11**90
    degree = 32 * 3840 * int(cup["cup"])
    degree_bound = int(field("intersection-degree.txt", "Bound for the signed primitive numerator's u-degree: "))
    assert degree == 17694720 and 2 * (degree_bound + abs(degree)) < 11**90
    ab11 = Fraction(degree, 16)
    bb3 = Fraction(2 * CUSP_EXPONENT, 243)
    bb11 = -7680 * (Fraction(82080, 243) + FINITE_BB)
    assert (ab11, bb3, bb11) == (1105920, 4423680, -2678784)
    return int(ab11), int(bb3), int(bb11)


def outside_endpoints(ball, places):
    scale = 10**places
    left = int((ball.lower() * scale).floor().unique_fmpz())
    right = int((ball.upper() * scale).ceil().unique_fmpz())

    def decimal(value):
        whole, fractional = divmod(value, scale)
        return f"{whole}.{fractional:0{places}d}"

    lo, hi = decimal(left), decimal(right)
    assert arb(lo) < ball < arb(hi)
    return lo, hi


def main():
    ctx.dps = 160
    aa = arb("[" + field("diagonal.txt", "AA at 7 ["))
    bb = arb("[" + field("diagonal.txt", "BB at 7 ["))
    ab = arb(field("mixed.txt", "Canonical mixed value at u=7:"))
    ab11, bb3, bb11 = frame_exponents()
    print(f"frame orders AB at 11 {ab11} BB at 3 {bb3} BB at 11 {bb11}")
    log3, log11 = arb(3).log(), arb(11).log()
    ab += ab11 * log11 / 7680
    bb += (bb3 * log3 + bb11 * log11) / 7680
    bb_total = bb + FINITE_BB.numerator * log11 / FINITE_BB.denominator
    determinant = aa * bb_total - ab**2
    assert aa < 0 and bb_total < 0 and determinant > 0
    for label, value in [
        ("AA infinity and total", aa), ("AB infinity and total", ab),
        ("BB infinity", bb), ("BB total", bb_total),
        ("absolute height determinant", determinant),
    ]:
        print(label, value.str(60))
    outward = outside_endpoints(determinant, 12)
    print("outward decimal regulator bounds", *outward)
    center = check_bands(*map(Fraction, outward))
    candidate_kappa = determinant * center.numerator / center.denominator
    print("R times recognized center", candidate_kappa.str(58))
    recorded = [
        line.removeprefix("precision_check=").split()[-1]
        for line in (CERTIFICATES / "pari.txt").read_text().splitlines()
        if line.startswith("precision_check=")
    ]
    assert len(recorded) == 2 and recorded[0] == recorded[1]
    printed_ratio = arb(recorded[0])
    # The stored precision check rounds to 29 fractional places.
    assert (candidate_kappa - printed_ratio).abs_upper() < arb("0.5e-29")
    print("matches the 29-place PARI/GP value of pari.txt at both precisions")
    discrepancy = abs(printed_ratio / candidate_kappa - 1)
    print("relative difference from the 29-place PARI/GP value", discrepancy.str(12))


if __name__ == "__main__":
    main()
