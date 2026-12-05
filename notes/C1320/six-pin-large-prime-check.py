#!/usr/bin/env python3
"""Replay: python3 notes/C1320/six-pin-large-prime-check.py [--check].

Stdlib exact arithmetic, no CAS. Native Ergodis SMT precedes a fresh bounded
Evolve campaign on the same edge-sign rule. Those interfaces do not expose
the marked quadratic/Jacobian calculation; that calculation is done here.
Output is finite evidence at specified points, not a general smoothness proof.
"""
import argparse
from fractions import Fraction
import itertools
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time


def rank(rows, p=None):
    a = [[x % p if p else Fraction(x) for x in row] for row in rows]
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        z = pow(a[r][c], -1, p) if p else 1 / a[r][c]
        a[r] = [x * z % p if p else x * z for x in a[r]]
        for i in range(len(a)):
            if i != r:
                z = a[i][c]
                a[i] = [(x - z * y) % p if p else x - z * y
                        for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def evaluate(q, x):
    return sum(c * x[i] * x[j] for (i, j), c in q.items())


def gradient(q, x):
    ans = [0] * len(x)
    for (i, j), c in q.items():
        ans[i] += c * x[j]
        ans[j] += c * x[i]
    return ans


def ergodis_checks(bindir):
    with tempfile.TemporaryDirectory(prefix='c1320-six-pin-') as td:
        d = Path(td)
        smt = d / 'edge.smt2'
        def cost(r, b):
            return r + r * (r - 1) // 2 + b * (b - 1) // 2

        # Each grounded obligation compares the change of the two original
        # edge costs to the independently specified red-minus-blue formula.
        cases = ['(set-logic QF_UFLIA)', '(declare-const delta Int)']
        for r in range(1, 6):
            for b in range(6):
                cases.extend([
                    '(push 1)',
                    f'(assert (= delta (- {cost(r, b)} {cost(r - 1, b + 1)})))',
                    f'(assert (not (= delta (- {r} {b}))))',
                    '(check-sat)',
                    '(pop 1)',
                ])
        smt.write_text('\n'.join(cases) + '\n')
        native = subprocess.run([str(bindir / 'ergodis'), 'smt', '-i', str(smt)],
                                capture_output=True, text=True)
        native_results = native.stdout.split()
        if native.returncode or native_results != ['unsat'] * 30:
            raise RuntimeError(f'native Ergodis SMT: {native.stdout} {native.stderr}')
        data = d / 'data.jsonl'
        rows = [{'id': 6*(r-1)+b, 'weight': 1,
                 'expected': cost(r, b) >= cost(r-1, b+1),
                 'values': [r, b]} for r in range(1, 6) for b in range(6)]
        assert all(cost(r,b)-cost(r-1,b+1) == r-b
                   for r in range(1,6) for b in range(6))
        header = {'schema': 'ergodis-campaign-data-v0', 'presentation': 'c1320-edge-sign-v1',
                  'problem': 'finite red-minus-blue edge cost sign',
                  'fields': ['red', 'blue'], 'rows': len(rows)}
        data.write_text('\n'.join(json.dumps(x) for x in [header] + rows) + '\n')
        seed = {'schema': 'ergodis-attack-plan-v0', 'name': 'red-at-least-blue',
                'role': 'diagnostic', 'expr': {'op': 'ge',
                'left': {'op': 'field', 'name': 'red'},
                'right': {'op': 'field', 'name': 'blue'}}}
        seeds = d / 'seeds.jsonl'
        seeds.write_text(json.dumps(seed) + '\n')
        run = d / 'run'
        log = (d / 'campaign.log').open('w')
        daemon = subprocess.Popen([str(bindir / 'ergodis-campaign'), '--data', str(data),
                                   '--run-dir', str(run), '--socket', str(d / 'sock')],
                                  stdout=log, stderr=log)
        try:
            for _ in range(100):
                if (run / 'manifest.json').exists():
                    break
                if daemon.poll() is not None:
                    raise RuntimeError((d / 'campaign.log').read_text())
                time.sleep(.05)
            ctl = [str(bindir / 'ergodisctl'), '--run-dir', str(run)]
            output = d / 'evolved.jsonl'
            evolved = subprocess.run(ctl + ['evolve', str(seeds), '--output', str(output),
                                     '--generations', '1', '--beam', '1', '--max-candidates', '8'],
                                     capture_output=True, text=True)
            if evolved.returncode:
                raise RuntimeError(evolved.stderr + evolved.stdout)
            results = [json.loads(line) for line in output.read_text().splitlines()]
            assert len(results) == 1
            evaluation = results[0]['result']['evaluation']
            assert evaluation['weighted_correct'] == 30
            assert evaluation['first_mismatch'] is None
            return {'native_unsat_obligations': len(native_results),
                    'evolve_summary': evolved.stdout.strip().split(' results=')[0],
                    'evolve_results': results, 'finite_rows': 30,
                    'old_cost': 'r + choose(r,2) + choose(b,2)',
                    'new_cost': '(r-1) + choose(r-1,2) + choose(b+1,2)',
                    'domain': {'r': [1, 5], 'b': [0, 5]}}
        finally:
            if daemon.poll() is None:
                subprocess.run([str(bindir / 'ergodisctl'), '--run-dir', str(run), 'shutdown'],
                               capture_output=True, timeout=5)
                daemon.wait(timeout=5)
            log.close()


def arithmetic_checks():
    A = [{(0, 1): 1, (0, 2): -1}, {(0, 1): 1, (1, 2): -1}]
    B = [{(0, 2): 1, (1, 1): -1}, {(0, 3): 1, (1, 2): -1},
         {(1, 3): 1, (2, 2): -1},
         {(0, 1): -120, (0, 2): 274, (0, 3): -225,
          (1, 3): 85, (2, 3): -15, (3, 3): 1}]
    assert all(evaluate(a, v) == 0 for a in A for v in
               ([1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1]))
    assert all(evaluate(b, [1, t, t*t, t*t*t]) == 0 for b in B for t in range(6))
    quadrics = []
    for i, j in itertools.combinations(range(3), 2):
        for a, b in itertools.combinations(range(4), 2):
            quadrics.append({(4*i+a, 4*j+b): 1, (4*i+b, 4*j+a): -1})
    for aa in A:
        for bb in B:
            q = {}
            for (i, j), c in aa.items():
                for (a, b), e in bb.items():
                    pair = tuple(sorted((4*i+a, 4*j+b)))
                    q[pair] = q.get(pair, 0) + c*e
            quadrics.append(q)
    monomials = list(itertools.combinations_with_replacement(range(12), 2))
    coefficients = [[q.get(m, 0) for m in monomials] for q in quadrics]
    points = [('marked_eta', [1, 2, 3], [1, 0, 0, 0], 9),
              ('frame_v', [1, 0, 0], [1, 0, 0, 1], 8),
              ('intersection', [1, 0, 0], [1, 0, 0, 0], 6)]
    records = []
    for name, v, eta, expected in points:
        x = [a*b for a in v for b in eta]
        assert all(evaluate(q, x) == 0 for q in quadrics)
        jac = [gradient(q, x) for q in quadrics]
        # Independent differential on the seven Segre parameters (v,eta).
        diff = [[*(evaluate(b, eta)*z for z in gradient(a, v)),
                 *(evaluate(a, v)*z for z in gradient(b, eta))]
                for a in A for b in B]
        ranks = {}
        for p in (None, 7):
            field = 'Q' if p is None else 'F7'
            actual, restricted = rank(jac, p), rank(diff, p)
            assert actual == 6 + restricted == expected
            ranks[field] = {'jacobian': actual, 'restricted_product_differential': restricted}
        records.append({'point': name, 'v': v, 'eta': eta, 'ranks': ranks})
    dim = {field: rank(coefficients, p) for field, p in [('Q', None), ('F7', 7)]}
    assert dim == {'Q': 26, 'F7': 26}
    return {'quadrics': len(quadrics), 'coefficient_rank': dim,
            'coefficient_columns': 78, 'points': records}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--ergodis-dir', type=Path,
        default=Path('/home/tavis/.cache/ergodis/target/ergodis-private/debug'))
    args = parser.parse_args()
    native_evolve = ergodis_checks(args.ergodis_dir)
    sys.dont_write_bytecode = True
    from six_pin_large_prime_words import check as check_association_words
    result = {'schema': 'c1320-six-pin-large-prime-check-v1',
              'ergodis': native_evolve, 'arithmetic': arithmetic_checks(),
              'association_words': check_association_words(),
              'dimension_counts': {'C5': 42, 'evaluation': 16, 'kernel': 26,
                  'minor_span': 18, 'product_span': 2*4,
                  'base_linear_spaces': 4+6, 'standard_grid_points': 3*4}}
    encoded = json.dumps(result, indent=2, sort_keys=True) + '\n'
    output = Path(__file__).with_suffix('.json')
    if args.check:
        assert output.read_text() == encoded, 'replay differs from tracked output'
        print('PASS: deterministic replay agrees')
    else:
        output.write_text(encoded)
        print('Wrote ' + str(output))


if __name__ == '__main__':
    main()
