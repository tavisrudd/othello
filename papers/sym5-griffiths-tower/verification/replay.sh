#!/usr/bin/env bash
# Exact standard-library replay; no external checkout or network access.
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
exec python3 -I -B - "$here/arithmetic" <<'PY'
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root = Path(sys.argv[1])
for line in (root / 'SHA256SUMS').read_text().splitlines():
    digest, name = line.split('  ', 1)
    if Path(name).name != name:
        raise SystemExit('Invalid checksum path')
    if hashlib.sha256((root / name).read_bytes()).hexdigest() != digest:
        raise SystemExit('Checksum mismatch: ' + name)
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
subprocess.run([sys.executable, '-I', '-B', str(root / 'serre-level.py'), '--check'], check=True)
subprocess.run([sys.executable, '-I', '-B', str(root / 'transport.py'), '--check'], check=True)
print('Exact tower, independent finite-field, Serre-level and transport certificates verified')
PY
