#!/usr/bin/env python3
"""Replay: python3 notes/C1320/dyadic-profile-native.py [--check].

Native Ergodis labels each local allocation before Evolve checks a proposed
rule. Includes totals zero through five as controls for exactly four reds.
Finite local constraints only; no assertion about lattice generation.
"""
import argparse
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HELPER = Path(__file__).with_name('crowded-ten-ergodis.py')
spec = importlib.util.spec_from_file_location('crowded_helper', HELPER)
helper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(helper)


def compositions(maximum, n):
    if n == 1:
        for k in range(maximum+1):
            yield (k,)
    else:
        for k in range(maximum+1):
            for tail in compositions(maximum-k, n-1):
                yield (k,)+tail


def native_label(bindir, k, blue, red):
    variables = [f'r{i}' for i in range(len(red))]
    lines = ['(set-logic QF_UFLIA)']
    for name, value in zip(variables, red):
        lines += [f'(declare-const {name} Int)', f'(assert (= {name} {value}))']
    lines += [f'(assert (= (+ {" ".join(variables)}) 4))',
              f'(assert (<= (+ r0 {k}) 4))']
    for i, b in enumerate(blue, 1):
        lines.append(f'(assert (<= r{i} {b}))')
        if b == 1:
            lines.append(f'(assert (= r{i} 0))')
    lines += ['(check-sat)']
    output = helper.invoke([str(bindir/'ergodis'), 'smt', '-i', '-'],
                           input='\n'.join(lines)+'\n').strip()
    assert output in ('sat', 'unsat'), output
    return output == 'sat'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--ergodis-dir', type=Path,
        default=Path('/home/tavis/.cache/ergodis/target/ergodis-private/debug'))
    args = parser.parse_args()
    profiles = [(1,(3,1,1)), (1,(2,2,1)), (2,(3,1)), (2,(2,2)), (3,(3,))]
    records, rows = [], []
    for k, blue in profiles:
        assert k+sum(blue) == 6 and k+len(blue) == 4
        survivors = []
        labels = []
        for red in compositions(5, len(blue)+1):
            native = native_label(args.ergodis_dir, k, blue, red)
            labels.append(native)
            if native:
                survivors.append(list(red))
            padded = list(red[1:])+[0]*(3-len(blue))
            caps = [0 if b == 1 else b for b in blue]+[0]*(3-len(blue))
            values = [sum(red), red[0], 4-k]
            for r, c in zip(padded, caps):
                values += [r,c]
            rows.append({'id':len(rows), 'weight':1, 'expected':native, 'values':values})
        records.append({'resident_pins':k, 'blue_arms':list(blue),
                        'tested_allocations':len(labels), 'surviving_red_allocations':survivors})
    print('Native Ergodis complete:', len(rows), 'allocations;',
          sum(row['expected'] for row in rows), 'survivors', flush=True)
    field = lambda name: {'op':'field','name':name}
    expr = {'op':'eq','left':field('total_red'),'right':{'op':'const','value':4}}
    for left, right in [('hub_red','hub_capacity')]+[(f'arm{i}_red',f'arm{i}_capacity') for i in range(3)]:
        expr = {'op':'and','left':expr,'right':{'op':'le','left':field(left),'right':field(right)}}
    header = {'schema':'ergodis-campaign-data-v0','presentation':'c1320-dyadic-demand-four-v1',
              'problem':'finite rooted six-pin/four-free allocations',
              'fields':['total_red','hub_red','hub_capacity']+
                list(itertools.chain.from_iterable((f'arm{i}_red',f'arm{i}_capacity') for i in range(3))),
              'rows':len(rows)}
    seed = {'schema':'ergodis-attack-plan-v0','name':'total-hub-and-arm-capacities',
            'role':'diagnostic','expr':expr}
    evolved = helper.evolve(args.ergodis_dir,header,rows,seed)
    evaluation = evolved[0]['result']['evaluation']
    assert evaluation['first_mismatch'] is None
    assert evaluation['weighted_correct'] == len(rows)
    result = {'schema':'c1320-dyadic-profile-native-v1', 'profiles':records,
              'tested_allocations':len(rows), 'surviving_allocations':sum(x['expected'] for x in rows),
              'helper_sha256':hashlib.sha256(HELPER.read_bytes()).hexdigest(),
              'evolve':evolved, 'total_red_control_domain':[0,5],
              'constraints':['total red = 4','hub red + resident pins <= 4',
                'arm red <= arm blue','singleton blue arm has zero reds'],
              'scope':'Only five demand-four profiles on a trivalent rooted hub; arm interiors and Hodge generation are not tested.'}
    encoded = json.dumps(result,sort_keys=True,indent=2)+'\n'
    output = Path(__file__).with_suffix('.json')
    if args.check:
        assert output.read_text() == encoded, 'replay mismatch'
    else:
        output.write_text(encoded)
    print('PASS native + Evolve:',len(rows),'cases;',result['surviving_allocations'],'survivors')


if __name__ == '__main__':
    main()
