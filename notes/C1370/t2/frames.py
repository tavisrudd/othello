"""Exact E4 logarithm coefficients at BST t=2; no analytic evaluation."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

t = F(2)
a = (2*t*t + 5)/(t*t - 1)
partner = -3-a
means = {2: (0, -3072, 0), 3: (2304, 2304, 0),
         7: (0, 0, 0), 19: (-576, 0, 0)}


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
    assert n == d == 1, "unrecorded prime in E4 scalar"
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
assert (a, partner) == (F(13, 3), F(-22, 3))
assert corrections == [{2: 1536, 3: -288, 19: -216},
                       {2: -512, 3: -288, 19: 288}, {}]
result = dict(t=str(t), a=str(a), a_partner=str(partner),
              family_mean_orders=means,
              signed_target_log_corrections=corrections,
              square_class_multiplier=19, excluded_primes=[2, 3, 7])
output = json.dumps(result, indent=2) + "\n"
if sys.argv[1:] == ["--check"]:
    assert Path(__file__).with_suffix(".json").read_text() == output
    print("t2 frame artifact: exact arithmetic and content checks passed")
elif sys.argv[1:]:
    raise SystemExit("usage: frames.py [--check]")
else:
    print(output, end="")
