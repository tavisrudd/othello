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
    timeout 120 rustc --edition=2024 -O native.rs --extern "ergodis=$ERGODIS_RLIB" -L "dependency=$(dirname -- "$ERGODIS_RLIB")" -o "$scratch/native" > "$scratch/compile.log" 2>&1 || { head -n 18 "$scratch/compile.log" >&2; exit 1; }
    # Native finite checks precede the holdout; rational function identities follow.
    "$scratch/native" > "$scratch/native.txt"
    cmp native.txt "$scratch/native.txt"
    python3 -B evolve.py "$scratch/native.txt" "$EVOLVE_RUNNER" "$scratch/evolve" > "$scratch/evolve.json"
    cmp evolve.json "$scratch/evolve.json"
fi
run_exact() {
    if command -v uv >/dev/null 2>&1; then uv run --no-project --with sympy==1.14.0 python -B check.py "$@";
    else python3 -B check.py "$@"; fi
}
run_exact > "$scratch/certificate.json"
cmp certificate.json "$scratch/certificate.json"
run_exact --finite > "$scratch/finite.txt"
cmp native.txt "$scratch/finite.txt"
python3 -B check-inputs.py
python3 -B manifest.py --check
printf 'PASS: generic A/B incidence sums, exact curve identities, two unit charts and finite rotation/control checks.\n'
