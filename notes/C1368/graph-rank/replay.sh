#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
root=$(git -C "$here" rev-parse --show-toplevel)
mode=${1:---check}
[[ $mode == --native || $mode == --check ]] || { echo 'expected --check or --native' >&2; exit 2; }
cd -- "$here"
sha256sum --strict --quiet -c SHA256SUMS
(cd "$root" && sha256sum --strict --quiet -c "$here/inputs.sha256")
out=$(mktemp -d)
trap 'rm -rf -- "$out"' EXIT
export PYTHONDONTWRITEBYTECODE=1
native=()
if [[ $mode == --native ]]; then
    artifact="${XDG_CACHE_HOME:-$HOME/.cache}/ergodis/target/ergodis-private/debug"
    export ERGODIS_RLIB="${ERGODIS_RLIB:-$artifact/deps/libergodis-9c2c036edc8169f1.rlib}"
    export EVOLVE_RUNNER="${EVOLVE_RUNNER:-$artifact/hadamard}"
    source "$root/notes/C1356/verification/native-env.sh"
    rustc --edition=2024 -C panic=abort -L "dependency=$(dirname -- "$ERGODIS_RLIB")" \
        --extern "ergodis=$ERGODIS_RLIB" "$root/notes/C1339/graph-structure/native.rs" -o "$out/rank"
    native=(--native "$out/rank")
fi
"${GP:-gp}" -fq transport-control.gp > "$out/control.jsonl" 2>"$out/gp.err"
[[ ! -s "$out/gp.err" ]] || { cat "$out/gp.err" >&2; exit 1; }
cmp transport-control.jsonl "$out/control.jsonl"
python3 -B check.py run --control "$out/control.jsonl" "${native[@]}" > "$out/rows.json"
cmp rows.json "$out/rows.json"
python3 - "$out/rows.json" <<'PY'
import json, sys
r = json.load(open(sys.argv[1]))
print("graph rows", r["matrix_A_B_mod_7"], "determinant", r["determinant_mod_7"], "rank", r["rank_mod_7"])
PY
