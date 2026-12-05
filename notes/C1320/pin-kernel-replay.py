#!/usr/bin/env python3
"""From the repository root: python3 notes/C1320/pin-kernel-replay.py --check."""
import argparse
import ast
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def integral_on(record, base, rays):
    b, g = base
    h, j = record['minor_slope']
    assert h*(b-record['free_depth']) + j*(g-record['gap']) == 0
    assert all(h*x+j*y == 0 for x,y in rays)
    for c, h, j in record['integral_conditions']:
        assert c+h*b+j*g >= 0 and all(h*x+j*y >= 0 for x,y in rays)


def recipes(record):
    chosen = []
    for col in record['chosen']:
        data = col['params']
        if col['family'] == 'proper':
            assert all(i < 6 for i in data['support'])
            chosen.append([0,list(data['support']),data['kernel_rows'],data['complement_rows']])
        else:
            t = record['slopes'][data['last']]
            assert data['z'] == (1,t,t*t)
            chosen.append([1,data['last'],col['prior_rows']])
    return chosen


def gp_input(record):
    args = [recipes(record), [c['anchor'] for c in record['chosen']], record['rows'],
            record['free_depth'],record['gap']]
    return 'pk_certificate('+','.join(map(str,args))+')'


def native_coverage(native, bindir, dyadic):
    # An arbitrary nonnegative integer pair outside all stated cells is impossible.
    cells = []
    for entry in dyadic:
        b,g = entry['base']
        rays = entry['rays']
        rel_b = '>=' if [1,0] in rays else '='
        rel_g = '>=' if [0,1] in rays else '='
        cells.append(f'(and ({rel_b} b {b}) ({rel_g} g {g}))')
    smt = '\n'.join(['(set-logic QF_UFLIA)','(declare-const b Int)','(declare-const g Int)',
                      '(assert (and (>= b 0) (>= g 0)))',
                      '(assert (not (or '+' '.join(cells)+')))', '(check-sat)'])
    result = native.controls.invoke([str(bindir/'ergodis'),'smt','-i','-'],input=smt).strip()
    assert result == 'unsat'
    return result


def compute(bindir, gp):
    # The main worker runs native controls and Evolve before the polynomial and word algebra.
    native = module('rado','pin-kernel-rado-native.py')
    rado = native.check(bindir)
    assert rado == json.loads((HERE/'pin-kernel-rado-native.json').read_text())
    search = module('words','pin-kernel-lines.py')
    odd = {}
    for p in (7,5,3):
        slopes = tuple(i%3+p*(i//3) for i in range(10))
        for b,g in ([(8,4),(5,0)] if p == 7 else [(8,4)]):
            case = search.run(p,b,g,slopes)
            integral_on(case,(1,int(g>0)),[(1,0)]+([(0,1)] if g else []))
            assert case['additions'] == dict(proper=24 if g else 26,conic=2 if g else 0)
            odd[(p,g)] = case

    sources = [odd[(7,4)],odd[(7,0)]]
    calls = [gp_input(case) for case in sources]
    for p in (3,5,7):
        for recipe in recipes(sources[0]):
            if recipe[0] == 1:
                calls.append(f'pk_direct({recipe},{p})')
    for p in (3,5,7):
        rr = odd[(p,4)]['rows']
        extra = [r for r in recipes(sources[0]) if r[0] == 1]
        calls.append(f'pk_check_proper({p},8,4,{rr},{extra})')
    source = 'read("notes/C1320/pin-kernel-three-arms.gp");\n'
    source += '\n'.join('iferr('+call+',err,print(err);quit(1));' for call in calls)+'\n'
    command = ([gp] if gp else ['nix','shell','nixpkgs#pari','-c','gp'])+['-fq','-s','256M']
    completed = subprocess.run(command,input=source,text=True,capture_output=True,
                               cwd=ROOT,timeout=180,check=True)
    assert not completed.stderr.strip(), completed.stderr
    rows = [ast.literal_eval(line) for line in completed.stdout.splitlines()]
    assert len(rows) == len(calls)
    chambers = []
    for case, (minor, bad, slope, inequalities, degree, rays) in zip(sources, rows[:2]):
        assert minor > 0 and all(p == 2 for p in bad)
        chambers.append(dict(sample=[case['free_depth'],case['gap']],
                             absolute_initial_minor=minor,exceptional_primes=bad,
                             two_weight_minor_slope=slope,integrality_bounds=inequalities,
                             largest_polynomial_degree=degree,additional_depth_masks=rays))
    dyadic = []
    for sample,base,rays in [
        ((8,4),(1,1),[[1,0],[0,1]]), ((8,0),(2,0),[[1,0]]),
        ((0,8),(0,3),[[0,1]]), ((1,0),(1,0),[]), ((0,2),(0,2),[]),
        ((0,1),(0,1),[]), ((0,0),(0,0),[])]:
        case = search.run(2,*sample)
        assert case['additions'] == dict(proper=26,conic=0)
        integral_on(case,base,rays)
        dyadic.append(dict(base=base, rays=rays, certificate=case))
    return dict(schema='c1320-six-pin-rado-kernel-v1', odd_controls=list(odd.values()),
                symbolic_chambers=chambers, direct_ten_row_controls=rows[2:8],
                hnf_annihilators=rows[8:],
                dyadic_cells=dyadic, dyadic_coverage=native_coverage(native,bindir,dyadic))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    parser.add_argument('--gp',help='use this PARI/GP executable instead of nix shell nixpkgs#pari')
    parser.add_argument('--ergodis-dir',type=Path,
                        default=Path('/home/tavis/.cache/ergodis/target/ergodis-private/debug'))
    args = parser.parse_args()
    data = compute(args.ergodis_dir,args.gp)
    text = json.dumps(data,sort_keys=True,separators=(',',':'))+'\n'
    path = HERE/'pin-kernel-certificate.json'
    if args.check:
        assert text == path.read_text(), 'certificate mismatch'
    else:
        path.write_text(text)
    print('PASS native/Evolve, polynomial chambers, direct determinants and dyadic cover')
