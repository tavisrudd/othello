#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
out=$(realpath -- "$1")
ulimit -v 4194304
artifact_dir="${XDG_CACHE_HOME:-$HOME/.cache}/ergodis/target/ergodis-private/debug"
export ERGODIS_RLIB="${ERGODIS_RLIB:-$artifact_dir/deps/libergodis-9c2c036edc8169f1.rlib}"
export EVOLVE_RUNNER="${EVOLVE_RUNNER:-$artifact_dir/hadamard}"
source ./native-env.sh
timeout 120 rustc --edition=2024 -O native.rs --extern "ergodis=$ERGODIS_RLIB" -L "dependency=$(dirname -- "$ERGODIS_RLIB")" -o "$out/native"
"$out/native" > "$out/local.csv"
python3 -B evolve.py "$out/local.csv" "$EVOLVE_RUNNER" "$out/evolve" > "$out/evolve.json"
