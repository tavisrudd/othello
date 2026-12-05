"""Native SMT labels and Evolve check for the shortest-limb criterion."""
from importlib.util import spec_from_file_location, module_from_spec
from itertools import product
import json
from pathlib import Path
import sys

sys.dont_write_bytecode=True
here=Path(__file__).resolve().parent
spec=spec_from_file_location('control',here/'crowded-ten-ergodis.py')
control=module_from_spec(spec)
spec.loader.exec_module(control)
bindir=Path.home()/'.cache/ergodis/target/ergodis-private/debug'


def main():
    rows=[]
    for lengths in product((1,2,3),repeat=4):
        for i,value in enumerate(lengths):
            query = ['(set-logic QF_UFLIA)','(declare-const m Int)',f'(assert (= m {value}))']
            query.extend(f'(assert (<= m {x}))' for x in lengths)
            ans=control.invoke([str(bindir/'ergodis'),'smt','-i','-'],input='\n'.join(query+['(check-sat)'])+'\n').strip()
            if ans not in ('sat','unsat'):
                raise ValueError(ans)
            rows.append(dict(id=len(rows),weight=1,expected=ans=='sat',values=[i,value,*lengths]))
    fields=['slot','candidate','first','second','third','fourth']
    header=dict(schema='ergodis-campaign-data-v0',presentation='c1320-depth-quad-shortest-limbs',
                problem='four-leaf singleton-transverse positions',fields=fields,rows=len(rows))
    def field(name):
        return dict(op='field',name=name)
    tests=[dict(op='le',left=field('candidate'),right=field(v)) for v in fields[2:]]
    expr=tests[0]
    for test in tests[1:]:
        expr=dict(op='and',left=expr,right=test)
    seed=dict(schema='ergodis-attack-plan-v0',name='shortest-limb',role='diagnostic',expr=expr)
    results=control.evolve(bindir,header,rows,seed)
    ev=results[0]['result']['evaluation']
    if ev['weighted_correct']!=len(rows) or ev['first_mismatch'] is not None:
        raise ValueError('Evolve disagrees with native labels')
    print(json.dumps(dict(native_rows=len(rows),positive=sum(r['expected'] for r in rows),
                          range=[1,3],evolve=results),sort_keys=True))


if __name__=='__main__':
    main()
