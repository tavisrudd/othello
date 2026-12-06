"""Integer separation for the three absolute orders (no L-value is used)."""

from fractions import Fraction
import json
from math import gcd
from pathlib import Path
from flint import arb, ctx

ctx.prec = 300
read = lambda name: json.loads(Path(name).read_text())
d = read("diagonal.json")
orders = []
for c in ("-2", "-1"):
    u = (2 * arb(d[c]["order_enclosure"])).unique_fmpz()
    assert u is not None and int(u) == d[c]["twice_order"] and int(u) % 2 == 0
    orders.append(int(u) // 2)
alpha = arb(7).log() / arb(2).log()
val = arb(read("mixed-cusp.json")["log_abs_c_plus"])
candidate = (val / arb(7).log() + arb(1) / 2).floor().unique_fmpz()
assert candidate is not None
k = int(candidate)
assert (val - k * arb(7).log()).contains(0)
# Bézout bounds for the generic abscissa map in report section 4.
x, y = 6, 11
first_x, first_y = 2 * x + 4 + 8, y + 8 + 4 * x
translated = first_x + 4 + 4
second_x, second_y = 2 * translated + 8 + 12, first_y + 12 + 4 * translated
scaled_x, scaled_y = second_x + 2, second_y + 3
slope = scaled_y + y + scaled_x + x
slot = 2 * slope + 4 + scaled_x + x + 2
assert (first_x, first_y, translated, scaled_x, scaled_y, slot) == (
    24,
    43,
    32,
    86,
    186,
    676,
)
assert 1 + 3 * slot <= 2048
H = 96 * 6**2 * 2048**3
limit = 2 * H + abs(k)
error = (abs(val - k * arb(7).log()) / arb(2).log()).abs_upper()
# Choose a rational approximant, then certify its error using only ball arithmetic.
denom = 10**75
n = (alpha * denom).floor().unique_fmpz()
r = Fraction(int(n), denom).limit_denominator(100 * limit)
p, s = r.numerator, r.denominator
assert s > limit and gcd(p, s) == 1
bound = limit * abs(s * alpha - p) + s * error
assert bound < arb("0.5")
assert all(i % 24 == 0 for i in [*orders, k])
print(
    json.dumps(
        {
            "dyadic_diagonals": orders,
            "mixed_at_seven": -k,
            "N_degree_bound": H,
            "s": s,
            "p": p,
            "integer_distance_upper": bound.str(12),
            "signed_target_log_corrections": [
                {"2": orders[0] // 24 - 384, "3": -288, "13": 288},
                {"2": orders[1] // 24 + 1536, "3": -288, "13": -216},
                {"7": -k // 24},
            ],
        },
        indent=2,
    )
)
