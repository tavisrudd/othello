#!/usr/bin/env bash
# Exact standard-library replay; no external checkout or network access.
# With --detector, also run the programs of detector-23 (NumPy and SymPy) and the
# Singular smoothness check of cross-check-23, regenerate every output of conjugate-47
# and conjugate-53 (PARI/GP, Singular, NumPy and SymPy) and run the PARI/GP replay of
# propagation-47 (see verification/README.md).
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
case "${1:-}" in
  '') detector=0 ;;
  --detector) detector=1 ;;
  *) echo "usage: $0 [--detector]" >&2; exit 2 ;;
esac
python3 -I -B - "$here" <<'PY'
import hashlib
from pathlib import Path
import subprocess
import sys

here = Path(sys.argv[1])
for root in (here / 'arithmetic', here / 'fixed-lines-23', here / 'cross-check-23', here / 'detector-23',
             here / 'conjugate-47', here / 'conjugate-53', here / 'value-table', here / 'propagation-47'):
    for line in (root / 'SHA256SUMS').read_text().splitlines():
        digest, name = line.split('  ', 1)
        if Path(name).name != name:
            raise SystemExit('Invalid checksum path')
        if hashlib.sha256((root / name).read_bytes()).hexdigest() != digest:
            raise SystemExit('Checksum mismatch: ' + root.name + '/' + name)
root = here / 'arithmetic'
subprocess.run([sys.executable, '-I', '-B', str(root / 'density23.py'), '--check'], check=True)
subprocess.run([sys.executable, '-I', '-B', str(root / 'sibling.py'), '--check'], check=True)
subprocess.run([sys.executable, '-I', '-B', str(root / 'velu.py'), '--check'], check=True)
subprocess.run([sys.executable, '-I', '-B', str(root / 'coefficient.py'), '--check'], check=True)
output = subprocess.check_output([sys.executable, '-I', '-B', str(root / 'independent.py')])
if output != (root / 'independent.out').read_bytes():
    raise SystemExit('Independent replay mismatch')
subprocess.run([sys.executable, '-I', '-B', str(here / 'fixed-lines-23' / 'enumerate.py'), '--check'],
               check=True)
subprocess.run([sys.executable, '-I', '-B', str(here / 'cross-check-23' / 'linalg.py'), '--check'],
               check=True)
for name in ('arith47.py', 'solve47.py', 'compare47.py'):
    subprocess.run([sys.executable, '-I', '-B', str(here / 'conjugate-47' / name), '--check'], check=True)
for name in ('arith53.py', 'solve53.py', 'compare53.py'):
    subprocess.run([sys.executable, '-I', '-B', str(here / 'conjugate-53' / name), '--check'], check=True)
subprocess.run([sys.executable, '-I', '-B', str(here / 'value-table' / 'value_table.py'), '--check'],
               check=True)
subprocess.run([sys.executable, '-I', '-B', str(here / 'propagation-47' / 'propagation47.py'), '--check'],
               check=True)
print('Exact certificate at 23, independent finite-field replay, second fixed-line enumeration '
      'and second linear algebra verified; arithmetic and linear algebra at 47 and 53 verified; '
      'value table and swap check verified; lift of 40 and family residues verified')
PY
if [[ $detector == 1 ]]; then
  bash "$here/conjugate-47/replay47.sh" &
  conjugate47=$!
  bash "$here/conjugate-53/replay53.sh" &
  conjugate53=$!
  bash "$here/detector-23/replay.sh"
  command -v Singular >/dev/null ||
    { echo "cross-check-23: Singular required (nix develop .#detector)" >&2; exit 1; }
  python3 -I -B - "$here/cross-check-23" <<'PY'
import json
from pathlib import Path
import sys
root = Path(sys.argv[1])
line = next(l for l in (root / 'smoothness.sing').read_text().splitlines() if l.startswith('// ORBIT '))
orbit = [[int(c) for c in word] for word in line.split()[2:]]
if orbit != json.loads((root / 'linalg.json').read_text())['orbit_O']:
    raise SystemExit('cross-check-23: orbit in smoothness.sing differs from the computed orbit')
PY
  (cd "$here/cross-check-23" && Singular -q smoothness.sing) | cmp - "$here/cross-check-23/smoothness.out"
  echo "Second smoothness check (Singular) verified: both reduced cubics smooth, Segre control singular"
  command -v gp >/dev/null ||
    { echo "propagation-47: PARI/GP required (nix develop .#detector)" >&2; exit 1; }
  gp -q -f "$here/propagation-47/propagation47.gp" </dev/null | cmp - "$here/propagation-47/propagation47-gp.txt"
  echo "Lift of 40 and family residues verified a second time (PARI/GP)"
fi
if [[ $detector == 1 ]]; then
  wait "$conjugate47"
  wait "$conjugate53"
fi
