#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
mode=${1:---check}
[[ "$mode" == --check || "$mode" == --generate || "$mode" == --exact-only ]] || { echo 'Expected --check, --generate or --exact-only' >&2; exit 2; }
ulimit -v 4194304
scratch=$(mktemp -d .replay.XXXXXX)
trap 'python3 -c "import shutil,sys; shutil.rmtree(sys.argv[1])" "$scratch"' EXIT
if [[ "$mode" != --exact-only ]]; then
    library=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis-private/debug/deps/libergodis-9c2c036edc8169f1.rlib"}
    runner=${EVOLVE_RUNNER:-"$HOME/.cache/ergodis/target/ergodis-private/debug/hadamard"}
    python3 - "$library" "$runner" <<'PY'
import hashlib
from pathlib import Path
import subprocess
import sys
expected = ['7621f6eade8a63206b18fd955977d549ccd8a754b183ac42c902ec38082ee066',
            '0242c6dc70799ac70f67892cd0a850b1f174b54492a571881ac6a7e7bf05aae6']
for name, digest in zip(sys.argv[1:], expected, strict=True):
    assert hashlib.sha256(Path(name).read_bytes()).hexdigest() == digest, f'Pinned artifact mismatch: {name}'
compiler = subprocess.check_output(['rustc','--version','--verbose'],text=True)
assert '\nrelease: 1.95.0\n' in compiler
assert '\ncommit-hash: 59807616e1fa2540724bfbac14d7976d7e4a3860\n' in compiler
PY
    timeout 120 rustc --edition=2024 -O -L "dependency=$(dirname -- "$library")" --extern "ergodis=$library" native.rs -o "$scratch/native"
    # Preserve the actual first-use and replay order: native, Evolve, exact integers.
    "$scratch/native" > "$scratch/native.txt"
    python3 -B evolve.py "$scratch/native" "$runner" "$scratch/evolve" > "$scratch/evolve.json"
fi
python3 -B check.py > "$scratch/certificate.json"
if [[ "$mode" == --exact-only ]]; then
    cmp certificate.json "$scratch/certificate.json"
else
    for name in native.txt evolve.json certificate.json; do
        if [[ "$mode" == --generate ]]; then cp -- "$scratch/$name" "$name"; else cmp -- "$name" "$scratch/$name"; fi
    done
fi
if [[ "$mode" == --generate ]]; then
    python3 - <<'PY'
import hashlib
from pathlib import Path
names = ['README.md','native.rs','evolve.py','check.py','replay.sh','marked-incidences.txt','squares.awk',
         'source-manifest.json','native.txt','evolve.json','certificate.json']
Path('sizes.txt').write_text(''.join(f'{Path(name).stat().st_size} {name}\n' for name in names))
Path('SHA256SUMS').write_text(''.join(f'{hashlib.sha256(Path(name).read_bytes()).hexdigest()}  {name}\n' for name in names+['sizes.txt']))
PY
fi
sha256sum --strict --check SHA256SUMS
printf 'PASS: 60 saturated pairs, 45 marked partial boxes, four stated variants and 88 full-period sample records.\n'
