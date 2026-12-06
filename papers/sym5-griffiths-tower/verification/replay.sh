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
import shutil
import subprocess
import sys
import tempfile

here = Path(sys.argv[1])
for root in (here / 'arithmetic', here / 'detector-23'):
    for line in (root / 'SHA256SUMS').read_text().splitlines():
        digest, name = line.split('  ', 1)
        if Path(name).name != name:
            raise SystemExit('Invalid checksum path')
        if hashlib.sha256((root / name).read_bytes()).hexdigest() != digest:
            raise SystemExit('Checksum mismatch: ' + root.name + '/' + name)
root = here / 'arithmetic'
with tempfile.TemporaryDirectory() as directory:
    work = Path(directory)
    shutil.copyfile(root / 'tower23.py', work / 'tower23.py')
    subprocess.run([sys.executable, '-I', '-B', str(work / 'tower23.py')],
                   check=True, stdout=subprocess.PIPE)
    if (work / 'tower23.json').read_bytes() != (root / 'tower23.json').read_bytes():
        raise SystemExit('Tower certificate mismatch')
output = subprocess.check_output([sys.executable, '-I', '-B',
                                  str(root / 'independent_replay.py')])
if output != (root / 'independent_replay.out').read_bytes():
    raise SystemExit('Independent replay mismatch')
for name in ('serre-level.py', 'transport.py', 'incidence.py'):
    subprocess.run([sys.executable, '-I', '-B', str(root / name), '--check'], check=True)
print('Exact tower, independent finite-field, Serre-level, transport and incidence certificates verified')
PY
if [[ $detector == 1 ]]; then
  bash "$here/detector-23/replay.sh"
fi
