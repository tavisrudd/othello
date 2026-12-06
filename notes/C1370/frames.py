"""Assemble C1354 family-frame diagonal and mixed log coefficients over Q."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys


def valuation(x, p):
    n, d = abs(x.numerator), x.denominator
    if not n:
        raise ValueError("horizontal divisor at the evaluation point")
    result = 0
    while n % p == 0:
        n //= p
        result += 1
    while d % p == 0:
        d //= p
        result -= 1
    return result


def assemble(t, means, primes):
    a = (2*t*t + 5)/(t*t-1)
    ap = -3-a
    corrections = [{}, {}, {}]
    for p in primes:
        for i, x in enumerate((a, ap, None)):
            mean = means[p][i]
            if mean is None:
                corrections[i][p] = None
                continue
            assert mean % 24 == 0
            correction = mean//24
            if x is not None:
                correction += 288*valuation((x+1)/3,p) - 192*valuation((x+2)/4,p)
            if correction:
                corrections[i][p] = correction
    return dict(t=str(t), a=str(a), a_partner=str(ap),
                family_mean_orders=means, signed_target_log_corrections=corrections)


case = sys.argv[1]
if case == "t6":
    means = {2:(0,-3072,0), 3:(-576,0,0), 5:(2304,2304,0), 7:(-576,0,-3072)}
    result = assemble(F(6),means,(2,3,5,7))
    assert result['signed_target_log_corrections'] == [
        {2:1536, 3:-504, 7:-216}, {2:-512, 7:288}, {7:-128}]
    result['square_class_multiplier'] = 35
else:
    raise SystemExit("unknown case")
print(json.dumps(result, indent=2))
