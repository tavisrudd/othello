"""Native SMT and Evolve controls for the strict boundary in the dyadic proof."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json
import runpy
import subprocess
import sys

sys.dont_write_bytecode = True
repo = Path(__file__).resolve().parents[3]
bindir = Path.home()/'.cache/ergodis/target/ergodis-private/debug'
evolve = runpy.run_path(str(repo/'notes/C1320/crowded-ten-ergodis.py'))['evolve']
rows = []
for denominator, numerator in product(range(1,6),range(1,26)):
    r = F(numerator,denominator)
    if r.denominator != denominator or r > 5:
        continue
    # Compare orders after clearing 12 times the denominator. At a fixed
    # r this closed SMT arithmetic test also covers the boundary r=4.
    const = 12*numerator
    two_z = 6*(4*denominator+numerator)
    linear = 3*(4*denominator+numerator)+2*(8*denominator+numerator)
    quadratic = 4*(8*denominator+numerator)
    clauses = ' '.join(f'(< {const} {x})' for x in (two_z,linear,quadratic))
    formula = '(set-logic QF_UFLIA)\n(assert (and '+clauses+'))\n(check-sat)\n'
    raw = subprocess.check_output([str(bindir/'ergodis'),'smt','-i','-'], input=formula, text=True,timeout=10).strip()
    assert raw in ('sat','unsat')
    label = raw == 'sat'
    assert label == (r<4)
    rows.append({'id':len(rows),'weight':1,'values':[numerator,4*denominator],'expected':label})
header = {'schema':'ergodis-campaign-data-v0','presentation':'c1370-odd-arm-strictness',
          'problem':'constant term has strictly smallest order','fields':['depth_numerator','four_denominator'],'rows':len(rows)}
seed = {'schema':'ergodis-attack-plan-v0','role':'diagnostic','name':'strict-four',
        'expr':{'op':'lt','left':{'op':'field','name':'depth_numerator'},
                'right':{'op':'field','name':'four_denominator'}}}
evaluation=evolve(bindir,header,rows,seed)[0]['result']['evaluation']
assert evaluation['weighted_correct']==len(rows)
print(json.dumps({'rows':rows,'evaluation':evaluation,
                  'scope':'positive reduced m/n <=5, n<=5; exact full interval proof in dyadic.org'},
                 sort_keys=True,indent=2))
