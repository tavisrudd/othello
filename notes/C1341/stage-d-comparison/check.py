"""Compare the published endpoint data using exact rational arithmetic."""
import json
import re
from fractions import Fraction
from pathlib import Path

here = Path(__file__).resolve().parent
notes = here.parents[1]
heights = (here.parent / "stage-b-target-height/certificate.txt").read_text()
analytic = json.loads((notes / "C1345/comparison.json").read_text())
pattern = r"^absolute height determinant \[([\d.]+) \+/- ([\d.e+-]+)\]$"
match = re.search(pattern, heights, re.MULTILINE)
if match is None:
    raise ValueError("missing absolute regulator enclosure")
center, radius = map(Fraction, match.groups())
assert center > radius > 0
q0 = Fraction(1, 2**13 * 11**3)
for label, data, tolerance in (
    ("direct", analytic, Fraction("5.08e-45")),
    ("central vanishing", analytic["using_paper_b_central_vanishing"], Fraction("3.21e-49")),
):
    k_min, k_max = map(Fraction, data["kappa"])
    assert 0 < k_min <= k_max
    lo = k_min / ((center + radius) * q0) - 1
    hi = k_max / ((center - radius) * q0) - 1
    assert -tolerance < lo <= 0 <= hi < tolerance
    print(f"{label}: q0={q0} enclosed; absolute relative discrepancy < {tolerance}")
