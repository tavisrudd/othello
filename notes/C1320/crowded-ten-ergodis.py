#!/usr/bin/env python3
"""Native Hall then bounded Evolve check of six-pin demand, p=2,3.

Replay from repository root: python3 notes/C1320/crowded-ten-ergodis.py --check
The optional rank-region pass tests the missing-arm rule on the explicit
ternary word-rank table. The geometric generation proof uses proper products.
The root is the hub; right vertices are the p+1-t unoccupied directions.
"""
import argparse
import json
import lzma
from pathlib import Path
import subprocess
import tempfile
import time


def invoke(args, **kwargs):
    result = subprocess.run(args, capture_output=True, text=True, timeout=20, **kwargs)
    if result.returncode:
        raise RuntimeError(result.stderr + result.stdout)
    return result.stdout


def check(bindir):
    cases = []
    # Native matching labels are computed before constructing the Evolve rule.
    for p in (2, 3):
        for k in range(1, 7):
            for t in range(0 if k == 6 else 1, min(6-k, p+1)+1):
                right = p+1-t
                graph = {'left_count': k, 'right_count': right,
                         'edges': [[i, j] for i in range(k) for j in range(right)]}
                result = json.loads(invoke([str(bindir/'ergodis'), 'hall', '-i', '-'],
                                          input=json.dumps(graph)))
                # Replay a returned matching or obstruction independently.
                matching = [x for x in result['matching'] if x is not None]
                assert len(matching) == len(set(matching)) == result['cardinality']
                assert all(0 <= j < right for j in matching)
                assert result['saturated'] == (len(matching) == k)
                if not result['saturated']:
                    left = result['deficient_left']
                    neighbors = sorted({j for i, j in graph['edges'] if i in left})
                    assert neighbors == result['deficient_right']
                    assert len(left) > len(neighbors)
                cases.append({'p': p, 'k': k, 't': t, 'available': right,
                              'saturated': result['saturated'],
                              'matching_size': result['cardinality'],
                              'deficiency': result['deficiency']})
    header = {'schema': 'ergodis-campaign-data-v0',
                  'presentation': 'c1320-six-pin-crowding-v1',
                  'problem': 'six-pin hub continuation allocation',
                  'fields': ['resident', 'occupied', 'valency'], 'rows': len(cases)}
    rows = [{'id': i, 'weight': 1, 'expected': row['saturated'],
                 'values': [row['k'], row['t'], row['p']+1]}
                for i, row in enumerate(cases)]
    seed = {'schema': 'ergodis-attack-plan-v0', 'name': 'demand-at-most-valency',
                'role': 'diagnostic', 'expr': {'op': 'le', 'left': {'op': 'add',
                'left': {'op': 'field', 'name': 'resident'},
                'right': {'op': 'field', 'name': 'occupied'}},
                'right': {'op': 'field', 'name': 'valency'}}}
    evaluations = evolve(bindir, header, rows, seed)
    ev = evaluations[0]['result']['evaluation']
    assert ev['first_mismatch'] is None and ev['weighted_correct'] == len(cases)
    assert all(row['saturated'] == (row['k']+row['t'] <= row['p']+1) for row in cases)
    return {'schema': 'c1320-crowded-ten-ergodis-v1', 'cases': cases,
            'case_count': len(cases), 'feasible_count': sum(x['saturated'] for x in cases),
            'native': 'ergodis hall; complete bipartite K(k,p+1-t); matching/obstruction replayed',
            'evolve': evaluations,
            'scope': 'All k=1..6, t=1..min(6-k,p+1), plus (k,t)=(6,0), at p=2,3; finite direction allocation only'}


def evolve(bindir, header, rows, seed):
    with tempfile.TemporaryDirectory(prefix='c1320-crowded-') as temporary:
        d = Path(temporary)
        data = d/'table.jsonl'
        data.write_text(''.join(json.dumps(x)+'\n' for x in [header]+rows))
        seeds = d/'seeds.jsonl'
        seeds.write_text(json.dumps(seed)+'\n')
        run = d/'run'
        with (d/'campaign.log').open('w') as log:
            daemon = subprocess.Popen([str(bindir/'ergodis-campaign'), '--data', str(data),
                         '--run-dir', str(run), '--socket', str(d/'socket')],
                         stdout=log, stderr=log)
            try:
                for _ in range(100):
                    if (run/'manifest.json').exists():
                        break
                    if daemon.poll() is not None:
                        raise RuntimeError((d/'campaign.log').read_text())
                    time.sleep(.05)
                ctl = [str(bindir/'ergodisctl'), '--run-dir', str(run)]
                output = d/'results.jsonl'
                invoke(ctl+['evolve', str(seeds), '--output', str(output),
                            '--generations', '1', '--beam', '1', '--max-candidates', '8'])
                evaluations = [json.loads(line) for line in output.read_text().splitlines()]
                assert len(evaluations) == 1
            finally:
                if daemon.poll() is None:
                    invoke([str(bindir/'ergodisctl'), '--run-dir', str(run), 'shutdown'])
                    daemon.wait(timeout=10)
    return evaluations


def rank_region(bindir, source):
    cases = [c for c in json.loads(lzma.decompress(source.read_bytes()))['cases'] if c['prime']==3]
    rows = [{'id': i, 'weight': 1, 'expected': len(c['witness'])==42,
             'values': [sum(bool(n) for n in c['counts'][2:]), 6]}
            for i,c in enumerate(cases)]
    header = {'schema': 'ergodis-campaign-data-v0', 'presentation': 'c1320-ternary-minors',
              'problem': 'pair and quartet generation', 'fields': ['occupied_outer','all_outer'],
              'rows': len(rows)}
    seed = {'schema':'ergodis-attack-plan-v0','role':'diagnostic','name':'missing-outer-arm',
            'expr':{'op':'lt','left':{'op':'field','name':'occupied_outer'},
                    'right':{'op':'field','name':'all_outer'}}}
    results = evolve(bindir, header, rows, seed)
    groups = {}
    for row in rows:
        arm_count, limit = row['values']
        key = ('missing' if arm_count < limit else 'all') + (
            '_full' if row['expected'] else '_deficient')
        groups[key] = groups.get(key,0) + 1
    correct = groups.get('missing_full',0) + groups.get('all_deficient',0)
    assert results[0]['result']['evaluation']['weighted_correct']==correct
    assert not groups.get('missing_deficient',0)
    return {'groups':groups,'evolve':results,
            'scope':'Only the ternary orbit representatives with direct word searches; an empty outward arm suffices on this finite table.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--rank-region', type=Path)
    parser.add_argument('--ergodis-dir', type=Path,
        default=Path('/home/tavis/.cache/ergodis/target/ergodis-private/debug'))
    args = parser.parse_args()
    result = check(args.ergodis_dir)
    if args.rank_region:
        result = rank_region(args.ergodis_dir,args.rank_region)
    text = json.dumps(result, sort_keys=True, indent=2)+'\n'
    output = Path(__file__).with_suffix('.json')
    if args.rank_region:
        output = output.with_name('crowded-ten-rank-region.json')
    if args.check:
        assert output.read_text() == text, 'replay mismatch'
    else:
        output.write_text(text)
    print('PASS',result['groups'] if args.rank_region else
          f"native Hall + Evolve: {result['case_count']} cases; {result['feasible_count']} feasible")


if __name__ == '__main__':
    main()
