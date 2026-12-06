"""Uncertified calibration: interval midpoints against 405/29^3, the density of
fractions in the direct quotient interval, and the two-smoothing scalar test."""
from fractions import Fraction as Q
from math import gcd, floor, ceil
import json
from pathlib import Path
import struct

HERE = Path(__file__).resolve().parent.parent


def load(name):
    return json.loads((HERE / name).read_text())


def require(ok, why):
    if not ok:
        raise ValueError(why)


direct = load("analytic/direct.json")["ordinary_derivatives"]["2"]["dense_full_exact_decimal"]
refined = load("analytic/refined.json")
comparison = load("periods/comparison.json")
lo, hi = map(Q, direct)
rlo, rhi = map(Q, refined["results"][-1]["refined_Lpp"])
flo, fhi = map(Q, comparison["twice_Omega_R"])
qstar = Q(405, 29**3)
target = qstar * (flo + fhi) / 2

# 1. Midpoints of the certified L'' intervals against q_* times 2 Omega R.
for name, (a, b) in (("direct", (lo, hi)), ("refined", (rlo, rhi))):
    mid = (a + b) / 2
    rel = abs(mid / target - 1)
    radius = (b - a) / 2 / target
    require(rel < Q(1, 10**13), "midpoint agreement " + name)
    print(f"{name} midpoint relative deviation from q_* {float(rel):.2e} "
          f"(certified relative radius {float(radius):.2e})")

# 2. Null calibration in the direct quotient interval.
qlo, qhi = map(Q, refined["stage_3"]["direct_q"])
count = 0
for n in range(1, 10**6 + 1):
    for m in range(ceil(qlo * n), floor(qhi * n) + 1):
        if gcd(m, n) == 1:
            count += 1
coarse_lo, coarse_hi = map(Q, comparison["q"])
shape_total = comparison["shape_count"]
expected = shape_total * (qhi - qlo) / (coarse_hi - coarse_lo)
require(10**4 < count < 2 * 10**4 and expected < Q(1, 10), "null calibration")
print(f"reduced fractions in the direct interval with max(m,n) <= 10^6: {count}")
print(f"expected shape-allowed fractions there at the coarse density: {float(expected):.3f}")

# 3. Two smoothings of the scalar evaluation (consistency of the functional equation).
data = (HERE / "analytic/central-value.cert").read_bytes()
header = struct.unpack_from("<I8sIIIQ32s", data)[2]
st = struct.Struct("<5d")
rows = [tuple(map(Q, r)) for r in st.iter_unpack(data[-2 * st.size:])]
(t1, _, _, a1, b1), (t2, _, _, a2, b2) = rows
require((t1, t2) == (1, Q(5, 4)) and max(a1, a2) <= min(b1, b2), "smoothing overlap")
print(f"L(3) at smoothing 1: [{float(a1):.3e}, {float(b1):.3e}]; "
      f"at smoothing 5/4: [{float(a2):.3e}, {float(b2):.3e}]; enclosures overlap")
