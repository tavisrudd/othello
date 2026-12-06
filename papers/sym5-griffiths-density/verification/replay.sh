#!/usr/bin/env bash
# Exact standard-library replay; no external checkout or network access.
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
exec python3 -I -B - "$here/arithmetic" <<'PY'
import hashlib
from pathlib import Path
import subprocess
import sys

root = Path(sys.argv[1])
for line in (root / 'SHA256SUMS').read_text().splitlines():
    digest, name = line.split('  ', 1)
    if Path(name).name != name:
        raise SystemExit('Invalid checksum path')
    if hashlib.sha256((root / name).read_bytes()).hexdigest() != digest:
        raise SystemExit('Checksum mismatch: ' + name)
subprocess.run([sys.executable, '-I', '-B', str(root / 'density23.py'), '--check'], check=True)
output = subprocess.check_output([sys.executable, '-I', '-B', str(root / 'independent.py')])
if output != (root / 'independent.out').read_bytes():
    raise SystemExit('Independent replay mismatch')
print('Exact certificate at 23 and independent finite-field replay verified')
PY
