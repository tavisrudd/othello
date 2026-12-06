#!/usr/bin/env bash
# Source this file before an optional native/Evolve replay.
: "${ERGODIS_RLIB:?set ERGODIS_RLIB to the pinned compatible Ergodis library}"
: "${EVOLVE_RUNNER:?set EVOLVE_RUNNER to the pinned Evolve executable}"
python3 - "$ERGODIS_RLIB" "$EVOLVE_RUNNER" <<'PY'
import hashlib
from pathlib import Path
import subprocess
import sys
expected=['7621f6eade8a63206b18fd955977d549ccd8a754b183ac42c902ec38082ee066',
          '0242c6dc70799ac70f67892cd0a850b1f174b54492a571881ac6a7e7bf05aae6']
for name,digest in zip(sys.argv[1:],expected,strict=True):
    assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest, f'Pinned artifact mismatch: {name}'
compiler=subprocess.check_output(['rustc','-vV'],text=True)
assert '\nrelease: 1.95.0\n' in compiler
assert '\ncommit-hash: 59807616e1fa2540724bfbac14d7976d7e4a3860\n' in compiler
PY
ERGODIS_RLIB=$(realpath -- "$ERGODIS_RLIB")
EVOLVE_RUNNER=$(realpath -- "$EVOLVE_RUNNER")
export ERGODIS_RLIB EVOLVE_RUNNER
