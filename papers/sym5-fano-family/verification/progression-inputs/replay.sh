#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --strict --quiet -c SHA256SUMS
work=$(mktemp -d "$PWD/.replay.XXXXXX")
trap 'rm -rf -- "$work"' EXIT
if [[ "${1:---check}" == --native ]]; then
    source ./native-env.sh
    timeout 120 rustc --edition=2024 -O native.rs --extern "ergodis=$ERGODIS_RLIB" -L "dependency=$(dirname -- "$ERGODIS_RLIB")" -o "$work/native"
    "$work/native" > "$work/native.txt"
    cmp native.txt "$work/native.txt"
    python3 -B evolve.py "$work/native.txt" "$EVOLVE_RUNNER" "$work/evolve" > "$work/evolve.json"
    cmp evolve.json "$work/evolve.json"
elif [[ "${1:---check}" != --check ]]; then exit 2; fi
python3 -B check.py > "$work/check.txt"
cmp check.txt "$work/check.txt"
cat "$work/check.txt"
