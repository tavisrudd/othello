"""Check the ten recorded native tail samples and the fixed-point precision budget."""
from fractions import Fraction as Q
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
LINE = re.compile(r"cutoff=(\d+) order=2 t0=1 tail_upper=(\S+)")


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def main():
    tails = {}
    for line in (HERE / "tails.txt").read_text().splitlines():
        match = LINE.fullmatch(line)
        require(match is not None, "unexpected native tail format")
        cutoff, bound = int(match[1]), match[2]
        require(cutoff not in tails and Q(bound) > 0, "duplicate cutoff or nonpositive bound")
        tails[cutoff] = bound
    require(len(tails) == 10, "incomplete survey")
    old = json.loads((HERE / "value.json").read_text())
    require(Q(old["ordinary_derivatives"]["2"][0]) > 19, "absolute-to-relative radius conversion")

    cases = [
        ("full width below 1e-4", "5e-5", 14500000000, 14600000000),
        ("20 significant digits", "19e-20", 65000000000, 66000000000),
        ("40 significant digits", "19e-40", 235000000000, 236000000000),
    ]
    results = []
    for label, radius, low, high in cases:
        half = Q(radius) / 2
        require(Q(tails[low]) > half > Q(tails[high]), "sampled budgets do not straddle the target")
        # C1624 afe::SUM_SHIFT and enclosure::arm_sum at 54d6aaf3d.
        # j=2 has multiplier 4/γ(3). Replace π by 3.14 for a strict lower bound.
        numerator = 16 * Q("3.14")**6 * high
        floor = numerator / 2**91
        necessary = next(bits for bits in range(256) if numerator / 2**(bits+1) < half)
        results.append({
            "target": label, "absolute_radius_budget": radius,
            "coefficient_tail_half_budget_exact": str(half),
            "samples": [[low, tails[low]], [high, tails[high]]],
            "quantization_radius_strict_lower_bound_exact": str(floor),
            "this_arm_exceeds_total_budget_at_90_fractional_bits": floor >= Q(radius),
            "necessary_fractional_bits_for_this_arm_to_fit_half_budget": necessary,
        })
    print(json.dumps({"kernel_revision": "54d6aaf3d", "fractional_bits": 90,
                      "tail_samples": len(tails), "budgets": results}, indent=2))


if __name__ == "__main__":
    main()
