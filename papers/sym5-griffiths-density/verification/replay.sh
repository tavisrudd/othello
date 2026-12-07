#!/usr/bin/env bash
# Exact standard-library replay; no external checkout or network access.
# With --detector, also run the slow independent evaluation of Lambda_23(cl B)
# (needs NumPy and SymPy; see verification/README.md).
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
for root in (here / 'arithmetic', here / 'fixed-lines-23', here / 'detector-23'):
    for line in (root / 'SHA256SUMS').read_text().splitlines():
        digest, name = line.split('  ', 1)
        if Path(name).name != name:
            raise SystemExit('Invalid checksum path')
        if hashlib.sha256((root / name).read_bytes()).hexdigest() != digest:
            raise SystemExit('Checksum mismatch: ' + root.name + '/' + name)
root = here / 'arithmetic'
subprocess.run([sys.executable, '-I', '-B', str(root / 'density23.py'), '--check'], check=True)
subprocess.run([sys.executable, '-I', '-B', str(root / 'sibling.py'), '--check'], check=True)
output = subprocess.check_output([sys.executable, '-I', '-B', str(root / 'independent.py')])
if output != (root / 'independent.out').read_bytes():
    raise SystemExit('Independent replay mismatch')
subprocess.run([sys.executable, '-I', '-B', str(here / 'fixed-lines-23' / 'enumerate.py'), '--check'],
               check=True)
print('Exact certificate at 23, independent finite-field replay and second fixed-line enumeration verified')
PY
if [[ $detector == 1 ]]; then
  bash "$here/detector-23/replay.sh"
fi
