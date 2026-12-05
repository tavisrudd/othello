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
    timeout 120 rustc --edition=2024 -O chordal.rs --extern "ergodis=$ERGODIS_RLIB" -L "dependency=$(dirname -- "$ERGODIS_RLIB")" -o "$scratch/chordal-native"
    timeout 120 rustc --edition=2024 -O pairs/native.rs --extern "ergodis=$ERGODIS_RLIB" -L "dependency=$(dirname -- "$ERGODIS_RLIB")" -o "$scratch/pair-native"
    # All native calculations precede Evolve, and Evolve precedes exact replay.
    "$scratch/chordal-native" > "$scratch/chordal-native.txt"
    (cd pairs && "$scratch/pair-native") > "$scratch/pair-native.txt"
    cmp chordal-native.txt "$scratch/chordal-native.txt"
    cmp pairs/native.txt "$scratch/pair-native.txt"
    mkdir "$scratch/chordal-evolve"
    python3 -B chordal-evolve.py "$scratch/chordal-native.txt" "$EVOLVE_RUNNER" "$scratch/chordal-evolve" > "$scratch/chordal-evolve.json"
    python3 -B pairs/evolve.py "$scratch/pair-native" "$EVOLVE_RUNNER" "$scratch/pair-evolve" > "$scratch/pair-evolve.json"
    cmp chordal-evolve.json "$scratch/chordal-evolve.json"
    cmp pairs/evolve.json "$scratch/pair-evolve.json"
fi
python3 -B chordal-rank.py > "$scratch/python-ranks.txt"
cmp chordal-native.txt "$scratch/python-ranks.txt"
if command -v uv >/dev/null 2>&1; then
    uv run --no-project --with sympy==1.14.0 python -B chordal-identities.py > "$scratch/chordal-identities.txt"
else
    python3 -B chordal-identities.py > "$scratch/chordal-identities.txt"
fi
cmp chordal-identities.txt "$scratch/chordal-identities.txt"
bash pairs/replay.sh --check
python3 -B check-inputs.py
python3 -B manifest.py --check
printf 'PASS: chordal identities and ranks; twenty exact type-II pair witnesses.\n'
