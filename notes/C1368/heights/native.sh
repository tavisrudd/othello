#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
root=$(git rev-parse --show-toplevel)
artifact="${XDG_CACHE_HOME:-$HOME/.cache}/ergodis/target/ergodis-private/debug"
export ERGODIS_RLIB="${ERGODIS_RLIB:-$artifact/deps/libergodis-9c2c036edc8169f1.rlib}"
export EVOLVE_RUNNER="${EVOLVE_RUNNER:-$artifact/hadamard}"
source "$root/notes/C1356/verification/native-env.sh"
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
record() {
    if [[ ${mode} == --record ]]; then cp "$tmp/$1" "$1"; else cmp "$tmp/$1" "$1"; fi
}
mode=${1:---check}
[[ $mode == --record || $mode == --check ]]
for src in routes local; do
    rustc --edition=2024 -O -C panic=abort -L "dependency=$(dirname -- "$ERGODIS_RLIB")" --extern "ergodis=$ERGODIS_RLIB" "$src.rs" -o "$tmp/$src"
    "$tmp/$src" >"$tmp/$src.txt"
    record "$src.txt"
done
python3 -B "$root/notes/C1349/arch-transport/route-evolve.py" "$tmp/routes.txt" "$EVOLVE_RUNNER" "$tmp/holdout" >"$tmp/route-evolve.json"
record route-evolve.json
