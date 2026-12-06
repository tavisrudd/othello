"""Bracket forecast-versus-control cutoffs using only the native tail bound."""
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction as Q
from functools import lru_cache
import json
import os
from pathlib import Path
import re
import subprocess

here = Path(__file__).resolve().parent
plan = here.parent / "derivative-plan"
reference = here.parent.parent / "C1349" / "second-derivative"
tool = os.environ.get("ERGODIS_TOOLS", Path.home() / ".cache/ergodis/target/ergodis-private/release/ergodis-tools")
bands = json.loads((plan / "bands.json").read_text())["derivative_bands"]
bands = {name: tuple(map(Q, ends)) for name, ends in bands.items()}
grid = 1_000_000
reserve = Q(1, 10**6)
practical = 973_000_000_000
@lru_cache(None)
def tail(m):
    record = subprocess.check_output([
        tool, "symmetric-power-l", "tail", "--curve", "0,0,0,26136,20555964",
        "--local", plan/"sym5.local", "--cutoff", str(m), "--derivative-order", "2",
        "--cutoffs", str(m),
    ], text=True)
    match = re.fullmatch(rf"cutoff={m} order=2 t0=1 tail_upper=(\S+)\n", record)
    assert match, record
    return Q(match[1])

def bracket(gap, finite_radius):
    def passes(m):
        return 2*(tail(m)+finite_radius) < gap
    lo, hi = 850_000, 1_000_000
    assert not passes(lo*grid) and passes(hi*grid)
    while hi-lo > 1:
        mid = (hi+lo)//2
        if passes(mid*grid):
            hi = mid
        else:
            lo = mid
    return [lo*grid, hi*grid]

def dec(value, digits, upper=False):
    with localcontext() as ctx:
        ctx.prec = 70
        rounding = ROUND_CEILING if upper else ROUND_FLOOR
        ans = Decimal(value.numerator)/Decimal(value.denominator)
        return str(ans.quantize(Decimal(1).scaleb(-digits),rounding=rounding))

gaps = {}
for key in ("Q/4", "Q/64", "4Q"):
    gap = max(bands["Q"][0]-bands[key][1], bands[key][0]-bands["Q"][1])
    assert gap > 0
    gaps[key] = gap
by_control = {key:{"gap_lower":dec(gap,18),
                   "tail_only_fail_pass":bracket(gap,Q(0)),
                   "reserved_fail_pass":bracket(gap,reserve)} for key,gap in gaps.items()}
gap = min(gaps.values())
limiting = min(gaps, key=gaps.get)
assert limiting == 'Q/4'
threshold = by_control[limiting]["reserved_fail_pass"][1]
assert practical == (threshold + 10**9-1)//10**9 * 10**9
tail_budget = gap/2-tail(practical)
assert tail_budget > reserve
baseline = json.loads((reference/"direct.json").read_text())
old_m = baseline["cutoff"]
lower, upper = map(Q,baseline["ordinary_derivatives"]["2"]["dense_truncated_exact_decimal"])
stats = {key:int(v) for key,v in re.findall(r'(value|check) exit=0 elapsed_seconds=(\d+)',
                                           (reference/"run-stats.txt").read_text())}
def costs(m):
    ratio = Q(m,old_m)
    root = next(Q(j,10_000) for j in range(10000,50000) if Q(j,10000)**4 >= ratio)
    return {stage:[dec(Q(seconds,3600)*ratio,1,True),dec(Q(seconds,3600)*ratio*root,1,True)]
            for stage, seconds in stats.items()}
print(json.dumps({"cutoff_grid":grid, "finite_radius_reserve":dec(reserve,6),
                  "by_control":by_control, "proposed_cutoff":practical,
                  "proposed_tail_upper":dec(tail(practical),18,True),
                  "total_half_width_must_be_less_than":dec(gap/2,18),
                  "available_finite_radius_lower":dec(tail_budget,18),
                  "width_with_reserved_radius_upper":dec(2*(tail(practical)+reserve),18,True),
                  "reference_finite_radius_upper":dec((upper-lower)/2,18,True),
                  "linear_finite_radius_projection_upper":dec((upper-lower)/2*Q(practical,old_m),15,True),
                  "hours_baseline_and_sensitivity_rounded_up":{
                      "tail_only_threshold":costs(by_control[limiting]["tail_only_fail_pass"][1]),
                      "reserved_threshold":costs(threshold),"proposed":costs(practical)},
                  "trace_shard_width":2**30,"proposed_shards":(practical+1+2**30-1)//2**30},indent=2))
