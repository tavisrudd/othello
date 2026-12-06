"""Independent rational interval assembly from the certified local and real entries."""

from fractions import Fraction as Q
import json
from pathlib import Path
import re
import sys


def read_interval(data, entry):
    numerators = data.get("intervals", data)[entry]
    assert len(numerators) == 2 and numerators[0] <= numerators[1]
    return tuple(Q(n, 10**data["places"]) for n in numerators)


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def scale(x, n):
    return tuple(sorted((n*x[0], n*x[1])))


def product(x, y):
    values = [a*b for a in x for b in y]
    return (min(values), max(values))


def contains(x, y):
    return x[0] <= y[0] <= y[1] <= x[1]


def log_unit(x):
    """Positive atanh series for log(x) on [1,2], including a geometric tail."""
    assert 1 <= x <= 2
    r = (x - 1)/(x + 1)
    terms = 60
    total = 2 * sum(r**(2*j+1)/(2*j+1) for j in range(terms))
    tail = 2*r**(2*terms+1)/((2*terms+1)*(1-r*r))
    return (total, total+tail)


def log_integer(p):
    k = p.bit_length()-1
    return add(scale(log_unit(Q(2)), k), log_unit(Q(p, 2**k)))


base = Path(sys.argv[1])
here = Path(__file__).resolve().parent
matrix = json.loads((here/"matrix.json").read_text())["local_height_over_log_p_AA_AB_BB"]
mixed = json.loads((here/"mixed.json").read_text())
diag = json.loads((here/"diagonal.json").read_text())
reported = json.loads((here/"regulator.json").read_text())

for data, key, controls in [(diag, "AA", ["AA_1/8","AA_1/12"]),
                            (diag, "BB", ["BB_1/8","BB_1/12"]),
                            (mixed, "AB", ["triangle","rectangle"])]:
    intervals = [read_interval(data, key)] + [read_interval(data, c) for c in controls]
    assert all(pair == intervals[0] for pair in intervals)

# The stored validation at the matching point is independent of the new paths.
def printed_seed(filename, prefix):
    lines = (base / filename).read_text().splitlines()
    (line,) = [v for v in lines if v.startswith(prefix + "[")]
    match = re.fullmatch(r"\[([^ ]+) \+/- ([^\]]+)\]", line[len(prefix):])
    assert match is not None
    midpoint, radius = map(Q, match.groups())
    return (midpoint - radius, midpoint + radius)


assert contains(read_interval(diag, "seed_AA"), printed_seed("diagonal.txt", "AA at 7 "))
assert contains(read_interval(mixed, "seed_AB"), printed_seed("mixed.txt", "Canonical mixed value at u=7: "))

totals = []
for i, key in enumerate(["AA", "AB", "BB"]):
    accum = read_interval(mixed if key == "AB" else diag, key)
    for p, row in matrix.items():
        accum = add(accum, scale(log_integer(int(p)), Q(row[i])))
    assert contains(read_interval(reported, "H_"+key), accum)
    totals.append(accum)
signed = add(product(totals[0], totals[2]), scale(product(totals[1], totals[1]), -1))
assert contains(read_interval(reported, "signed_determinant"), signed)
assert signed[1] < 0 or signed[0] > 0
absolute = scale(signed, -1) if signed[1] < 0 else signed
outer = read_interval(reported, "R")
assert contains(outer, absolute) and outer[0] > 0 and outer[1]-outer[0] < Q(1,10**6)
print("PASS: two contours per entry, seed inputs, rational log bounds and absolute determinant enclosure.")
