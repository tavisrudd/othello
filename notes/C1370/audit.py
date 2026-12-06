"""Second rational-only check of both frozen unit-fraction candidates."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
import json

base = Path(__file__).resolve().parent
results = []
for case, multiplier in [('t6',35),('t4-3',13)]:
    data = json.loads((base/case/'comparison.json').read_text())
    lo, hi = (F(data['q'][key]) for key in ('lower','upper'))
    # Unit fractions in [lo,hi] have integer denominator in [1/hi,1/lo].
    lower_d, upper_d = 1/hi, 1/lo
    d = -(-lower_d.numerator//lower_d.denominator)
    assert d == upper_d.numerator//upper_d.denominator and d > 1
    cap = data['candidate_bound']
    assert d <= cap and hi-lo < F(1,cap**2)
    # Every positive fraction with smaller denominator is at least 1/(d-1).
    assert hi < F(1,d-1)
    q = F(1,d)
    assert data['all_registered_matches'] == [str(q)]
    assert data['minimum_denominator'] == d
    scaled = q*multiplier
    for k in (scaled.numerator,scaled.denominator):
        for p in (2,3):
            while k % p == 0:
                k //= p
        assert isqrt(k)**2 == k
    results.append(dict(case=case,unique=str(q),minimum_denominator=d,
                        scaled=str(scaled),separation_bound=f'1/{cap**2}'))
print(json.dumps(results,indent=2))
