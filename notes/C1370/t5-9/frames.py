"""Exact E4 signed frame assembly at BST t=5/9; no analytic evaluation."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

t = F(5, 9)
a = (2*t*t + 5)/(t*t - 1)
partner = -3-a
means = {2: (9984, 9984, 0), 3: (0, -576, 0), 5: (0, 0, 0),
         7: (-1152, 0, -3072), 19: (0, -576, 0)}


def orders(value):
    n, d = abs(value.numerator), value.denominator
    assert n
    result = {}
    for p in means:
        k = 0
        while n % p == 0:
            n //= p
            k += 1
        while d % p == 0:
            d //= p
            k -= 1
        result[p] = k
    assert n == d == 1, "unrecorded E4 prime"
    return result


corrections = []
for i, x in enumerate((a, partner)):
    first, second = orders((x+1)/3), orders((x+2)/4)
    row = {}
    for p, values in means.items():
        assert values[i] % 24 == 0
        value = values[i]//24 + 288*first[p] - 192*second[p]
        if value:
            row[p] = value
    corrections.append(row)
corrections.append({p: v[2]//24 for p, v in means.items() if v[2]})
assert (a, partner) == (F(-65, 8), F(41, 8))
assert corrections == [{2: 512, 7: -432, 19: 288},
                       {2: 512, 3: -504, 7: 576, 19: -216}, {7: -128}]
result = dict(t=str(t), a=str(a), a_partner=str(partner),
              family_mean_orders=means,
              signed_target_log_corrections=corrections,
              square_class_multiplier=133, excluded_primes=[2, 3])
output = json.dumps(result, indent=2) + "\n"
if sys.argv[1:] == ["--check"]:
    assert Path(__file__).with_suffix(".json").read_text() == output
    print("t5-9 frame artifact: exact arithmetic and content checks passed")
elif sys.argv[1:]:
    raise SystemExit("usage: frames.py [--check]")
else:
    print(output, end="")
