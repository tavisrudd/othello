#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
root=$(git rev-parse --show-toplevel)
artifact="${XDG_CACHE_HOME:-$HOME/.cache}/ergodis/target/ergodis-private/debug"
export ERGODIS_RLIB="${ERGODIS_RLIB:-$artifact/deps/libergodis-9c2c036edc8169f1.rlib}"
export EVOLVE_RUNNER="${EVOLVE_RUNNER:-$artifact/hadamard}"
source "$root/notes/C1356/verification/native-env.sh"
work=$(mktemp -d "$PWD/.native.XXXXXX")
trap 'rm -rf -- "$work"' EXIT
ulimit -v 4194304
for item in 'native native' 'corners corners-native'; do
  read -r program result <<< "$item"
  rustc --edition=2024 -O -C overflow-checks=on "$program.rs" --extern "ergodis=$ERGODIS_RLIB" -L "dependency=$(dirname -- "$ERGODIS_RLIB")" -o "$work/$program"
  "$work/$program" > "$work/$result.txt"
  cmp "$result.txt" "$work/$result.txt"
done
printf 'PASS native node, secant and corner checks\n'
