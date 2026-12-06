"""Translate the registered four rational values to outward derivative bands."""
from fractions import Fraction as Q
import json
from pathlib import Path
import re

base = Path(__file__).resolve().parent
period = (base.parent/'primitive-period'/'period.txt').read_text()
omega = re.search(r'^Omega: \[([^,]+), ([^\]]+)\]$', period, re.M)
assert omega
obj = json.loads((base.parent/'heights'/'regulator.json').read_text())
factor = [2*Q(n,10**obj['places'])*Q(omega.group(i)) for i,n in enumerate(obj['R'],1)]
assert 0 < factor[0] <= factor[1]
def decimal(n, digits):
    scale = 10**digits
    return f'{n//scale}.{n%scale:0{digits}d}'

def bounds(pair, digits=18):
    lo, hi = pair
    scale = 10**digits
    return [decimal(int(lo*scale//1), digits), decimal(int(-(-hi*scale//1)), digits)]

forecast = Q(81,877952)
choices = [('Q/64',forecast/64),('Q/4',forecast/4),('Q',forecast),('4Q',4*forecast)]
bands = [(name,[q*x for x in factor]) for name,q in choices]
gap = min(right[0]-left[1] for (_,left),(_,right) in zip(bands,bands[1:]))
# The strict inequality leaves half of the gap for finite errors and outward rounding.
cutoffs = [(int(m), Q(t)) for m,t in re.findall(
    r'cutoff=(\d+) order=2 t0=1 tail_upper=([^\s]+)', (base/'tails.txt').read_text())]
m, tail = next((m,t) for m,t in cutoffs if 4*t < gap)
stats = (base.parent.parent/'C1349'/'second-derivative'/'run-stats.txt').read_text()
scale_cutoff = Q(m, 14600000000)
# A sensitivity case for prime-by-prime baby-step/giant-step work.
# Bound the fourth root above, to three decimal places, using integers.
root_millis = next(j for j in range(1000,10000) if Q(j,1000)**4 >= scale_cutoff)
hours = {}
for stage, seconds in re.findall(r'(value|check) exit=0 elapsed_seconds=(\d+)', stats):
    projected = Q(int(seconds),3600)*scale_cutoff
    hours[stage] = {'constant_throughput':bounds([projected,projected],1),
                    'fourth_root_cost_scenario_upper':bounds([projected,projected*Q(root_millis,1000)],1)[1]}
assert set(hours) == {'value','check'}
print(json.dumps({'factor_2_Omega_R':bounds(factor),'derivative_bands':{k:bounds(x) for k,x in bands},
                  'minimum_gap_lower':bounds([gap,gap])[0],'cutoff':m,
                  'tail_upper_rounded_up':bounds([tail,tail])[1],
                  'finite_radius_budget':bounds([gap/4,gap/4])[0], 'eight_thread_wall_hours':hours}, indent=2))
