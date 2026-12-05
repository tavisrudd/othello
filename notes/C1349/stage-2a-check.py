#!/usr/bin/env python3
"""Replay the kernel interface check and the local obstruction for u=3/2."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
FAMILY = ROOT / 'papers/sym5-fano-heights/verification/family-central'
CURVE = '0,0,0,-3024,-26136'


def call(args, *, check=True):
    return subprocess.run(args, check=check, text=True, capture_output=True,
                          cwd=ROOT, timeout=45)


def valuation(value, p):
    assert value
    n = 0
    while value % p == 0:
        n += 1
        value //= p
    return n


def checks(tool):
    cli = [tool, 'symmetric-power-l']
    help_text = call(cli+['--help']).stdout
    commands = [line.split()[0] for line in help_text.split('Commands:\n')[1]
                .split('\n\n')[0].splitlines()]
    assert commands == ['ap','value','check','tail','help']
    options = call(cli+['value','--help']).stdout
    assert '--twice-s' in options and '--derivative' not in options
    refusal = call(cli+['value','--curve',CURVE,'--local',str(FAMILY/'sym5.local'),
                        '--twice-s','6','--cutoff','1','--derivative-order','2'], check=False)
    assert refusal.returncode == 2 and "unexpected argument '--derivative-order'" in refusal.stderr

    probes = (7, 11, 71)
    with tempfile.TemporaryDirectory(prefix='c1349-local-') as directory:
        primes = Path(directory)/'primes'
        primes.write_text(''.join(f'{p}\n' for p in probes))
        native = call(cli+['ap','--curve',CURVE,'--primes',str(primes),'--verify'])
    traces = dict(tuple(map(int,line.split())) for line in native.stdout.splitlines())
    assert set(traces) == set(probes)
    # Independently count affine solutions and the smooth point at infinity.
    a, b = -3024,-26136
    for p in probes:
        count = 1+sum((y*y-x**3-a*x-b) % p == 0 for x in range(p) for y in range(p))
        assert traces[p] == p+1-count
    disc = -16*(4*a**3+27*b*b)
    c4 = -48*a
    p = 29
    roots = [x for x in range(p) if (x**3+a*x+b)%p == (3*x*x+a)%p == 0]
    assert roots == [15]
    tangent_slopes = [y for y in range(p) if (y*y-3*roots[0]) % p == 0]
    assert tangent_slopes == [4,25]
    assert valuation(disc,p) == 3 and valuation(c4,p) == 0
    assert disc % 11 != 0
    graph = json.loads((HERE/'graphs/rows.json').read_text())
    m = graph['matrix_A_B_mod_7']
    assert (m[0][0]*m[1][1]-m[0][1]*m[1][0]) % 7 == graph['det_mod_7'] != 0
    central = call(['bash',str(FAMILY/'replay.sh')]).stdout.splitlines()
    assert central == (FAMILY/'enclosure.txt').read_text().splitlines()
    return {
        'kernel': {'commands':commands,'value_accepts_twice_s':True,
                   'derivative_order_probe_exit':refusal.returncode,
                   'certificate_sha256':hashlib.sha256((FAMILY/'central-value.cert').read_bytes()).hexdigest(),
                   'fast_central_replay':central},
        'local': {'curve':[0,0,0,a,b],'discriminant':disc,'c4':c4,
                  'v29_discriminant':valuation(disc,p),'v29_c4':valuation(c4,p),
                  'double_root_mod_29':roots[0],'tangent_slopes_mod_29':tangent_slopes,
                  'good_prime_traces':traces,'order_at_71':72-traces[71],
                  'sym5_monodromy_nonzero_coefficients':list(range(1,6))},
        'imported_graph': {'primes':graph['primes'],'rows':m,'det_mod_7':graph['det_mod_7']},
        'coefficient_prime_lower_bound':4*3+2
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    parser.add_argument('--tool',type=Path,
                        default=Path.home()/'.cache/ergodis/target/ergodis-private/release/ergodis-tools')
    args = parser.parse_args()
    data = json.dumps(checks(args.tool),indent=2,sort_keys=True)+'\n'
    target = HERE/'stage-2a-check.json'
    if args.check:
        assert data == target.read_text(), 'stage-2a certificate mismatch'
    else:
        target.write_text(data)
    print('PASS scalar interface, central certificate, local reduction and graph determinant')
