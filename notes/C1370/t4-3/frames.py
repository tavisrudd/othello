"""Exact logarithm coefficients for E4 at the integral parameters 11,-14."""
from fractions import Fraction as F
import json

a, partner = F(11), F(-14)
# D(x)=-288 log|(x+1)/3| +192 log|(x+2)/4|. The four integers
# below clear the two rational logarithms without numerical evaluation.
means = {2:(1536,0,0), 3:(0,-576,0), 7:(0,0,-3072), 13:(-576,0,0)}


def orders(value):
    n, d = abs(value.numerator), value.denominator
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
    assert n == d == 1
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
corrections.append({p:v[2]//24 for p,v in means.items() if v[2]})
assert corrections == [{2:1024, 13:-216}, {3:-504, 13:288}, {7:-128}]
print(json.dumps(dict(t='4/3', a=str(a), a_partner=str(partner), family_mean_orders=means,
                      signed_target_log_corrections=corrections, square_class_multiplier=13),
                 indent=2))
