"""Exact ramification-index-two valuations for E8's crossing chart at seven."""
from pathlib import Path
import json
import runpy
import subprocess
import sys

sys.dont_write_bytecode = True
base = Path(__file__).resolve().parents[3]
bindir = Path.home()/'.cache/ergodis/target/ergodis-private/debug'
evolve = runpy.run_path(str(base/'notes/C1320/crowded-ten-ergodis.py'))['evolve']
rows, table = [], []
for t in range(2,48):
    if t%7==0:
        continue
    # Omit the two classes ±1 mod 49 where the thickness needs another digit.
    plus, minus = int((t+1)%7==0), int((t-1)%7==0)
    two_s = 1-plus-minus
    x, y = two_s+2*plus,two_s+2*minus
    assert x+y==2
    # Verify these two integer valuations from the chart's defining linear equations.
    formula = f'''(set-logic QF_UFLIA)
(declare-const X Int) (declare-const Y Int)
(assert (= (+ X Y) 2))
(assert (= (- X Y) {2*(plus-minus)}))
(assert (not (and (= X {x}) (= Y {y}))))
(check-sat)
'''
    result=subprocess.check_output([str(bindir/'ergodis'),'smt','-i','-'],input=formula,text=True,timeout=15)
    assert result.strip()=='unsat'
    table.append(dict(t_mod49=t,twice_vX=x,twice_vY=y))
    rows.append(dict(id=len(rows),weight=1,values=[plus,minus],expected=x==y))
header=dict(schema='ergodis-campaign-data-v0',presentation='c1370-seven-crossing',problem='balanced mixed order',
            fields=['vplus','vminus'],rows=len(rows))
seed=dict(schema='ergodis-attack-plan-v0',name='equal-depths',role='diagnostic',
          expr={'op':'eq','left':{'op':'field','name':'vplus'},'right':{'op':'field','name':'vminus'}})
score=evolve(bindir,header,rows,seed)[0]['result']['evaluation']
assert score['weighted_correct']==len(rows)
assert table[0]==dict(t_mod49=2,twice_vX=1,twice_vY=1)
print(json.dumps(dict(scope='40 of the 42 units modulo 49; classes ±1 omitted',table=table,
                      evaluation=score),indent=2,sort_keys=True))
