#!/usr/bin/env python3
"""Native dimension controls, then a finite Evolve rule, for the six-pin kernel."""
import argparse
import importlib.util
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
root = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("controls", root / "crowded-ten-ergodis.py")
controls = importlib.util.module_from_spec(spec)
spec.loader.exec_module(controls)


def check(bindir):
    # s = selected free rows, r = their rank, k = combined annihilator rank.
    # In the equality case the number n of active pins is bounded by the
    # eigenline argument; the s selected frees and 6-n inactive pins share
    # the 5-k dimensional kernel. Native SMT eliminates the unknown n.
    domain = [(s, r, k) for s in (2, 3, 4) for r in range(1, s+1)
              for k in range(1, 6)]
    program = ['(set-logic QF_UFLIA)', '(declare-const n Int)']
    for s, r, k in domain:
        m = 5-s
        program += ['(push 1)', f'(assert (< {s} {2*r}))',
                    f'(assert (<= {m} {k}))', f'(assert (<= {k} {5-r}))',
                    f'(assert (and (<= {m} n) (<= n 6)))',
                    f'(assert (=> (= {m} {k}) (<= n {m})))',
                    f'(assert (<= (- {s+6} n) {2*(5-k)}))',
                    '(check-sat)', '(pop 1)']
    labels = controls.invoke([str(bindir / 'ergodis'), 'smt', '-i', '-'],
                             input='\n'.join(program)+'\n').split()
    assert len(labels) == len(domain) and set(labels) == {'sat', 'unsat'}
    rows = [dict(id=i, weight=1, expected=(label == 'sat'), values=list(triple))
            for i, (triple, label) in enumerate(zip(domain, labels))]
    feasible = [row['values'] for row in rows if row['expected']]
    assert feasible == [[3, 2, 3], [4, 3, 2]]
    field = lambda name: {'op': 'field', 'name': name}
    const = lambda value: {'op': 'const', 'value': value}
    def eq(left, right):
        return {'op':'eq', 'left':left, 'right':right}
    def add(left, right):
        return {'op':'add', 'left':left, 'right':right}
    expr = {'op':'and', 'left':{'op':'ge', 'left':field('selected'), 'right':const(3)},
            'right':{'op':'and', 'left':eq(add(field('rank'),const(1)),field('selected')),
                     'right':eq(add(field('rank'),field('image')),const(5))}}
    header = dict(schema='ergodis-campaign-data-v0', presentation='c1320-rado-dimensions-v1',
                  problem='six-pin determinant dimension constraints after duality',
                  fields=['selected','rank','image'], rows=len(rows))
    seed = dict(schema='ergodis-attack-plan-v0', name='two-remaining-cases',
                role='diagnostic', expr=expr)
    evolved = controls.evolve(bindir, header, rows, seed)
    evaluation = evolved[0]['result']['evaluation']
    assert evaluation['first_mismatch'] is None and evaluation['weighted_correct'] == len(rows)
    return dict(domain='2<=s<=4, 1<=r<=s, 1<=k<=5', feasible=feasible,
                native_labels=labels, evolve=evolved)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--ergodis-dir', type=Path,
                        default=Path('/home/tavis/.cache/ergodis/target/ergodis-private/debug'))
    args = parser.parse_args()
    result = check(args.ergodis_dir)
    serialized = json.dumps(result, sort_keys=True, indent=2)+'\n'
    target = Path(__file__).with_suffix('.json')
    if args.check:
        assert target.read_text() == serialized
    else:
        target.write_text(serialized)
    print('PASS', len(result['native_labels']), 'native dimension profiles; Evolve matched')
