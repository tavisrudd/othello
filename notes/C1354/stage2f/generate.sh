#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
out=$(realpath -- "$1")
ulimit -v 3900000
art="${XDG_CACHE_HOME:-$HOME/.cache}/ergodis/target/ergodis-private/debug"
export ERGODIS_RLIB="${ERGODIS_RLIB:-$art/deps/libergodis-9c2c036edc8169f1.rlib}"
export EVOLVE_RUNNER="${EVOLVE_RUNNER:-$art/hadamard}"
source ../stage2e/native-env.sh
rustc --edition=2024 -O native.rs --extern "ergodis=$ERGODIS_RLIB" -L "dependency=$(dirname -- "$ERGODIS_RLIB")" -o "$out/native"
"$out/native" > "$out/native.csv"
python3 -B evolve.py "$out/native.csv" "$EVOLVE_RUNNER" "$out/evolve" > "$out/evolve.json"
