#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
mode=${1:---check}
[[ "$mode" == --check || "$mode" == --native ]] || { echo 'Expected --check or --native' >&2; exit 2; }
ulimit -v 4194304
scratch=$(mktemp -d "$(pwd)/.replay.XXXXXX")
trap 'rm -rf -- "$scratch"' EXIT
if [[ "$mode" == --native ]]; then
    source ./native-env.sh
    timeout 120 rustc --edition=2024 -O native.rs --extern "ergodis=$ERGODIS_RLIB" -L "dependency=$(dirname -- "$ERGODIS_RLIB")" -o "$scratch/native"
    "$scratch/native" > "$scratch/native.txt"
    cmp native.txt "$scratch/native.txt"
    python3 -B evolve.py "$scratch/native" "$EVOLVE_RUNNER" "$scratch/evolve" > "$scratch/evolve.json"
    cmp evolve.json "$scratch/evolve.json"
fi
python3 -B rank.py > "$scratch/ranks.txt"
cmp native.txt "$scratch/ranks.txt"
python3 -B check.py > "$scratch/certificate.json"
cmp certificate.json "$scratch/certificate.json"
python3 -B check-inputs.py
python3 -B manifest.py --check
printf 'PASS: sixty saturated pairs, forty-five marked partial boxes and eighty-eight full-period sample records.\n'
