#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
here=$PWD
root=$(git rev-parse --show-toplevel)
mode=${1:---check}
[[ $mode == --check || $mode == --native ]] || exit 2
sha256sum --strict --quiet -c SHA256SUMS
(cd "$root" && sha256sum --strict --quiet -c "$here/inputs.sha256")
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
if [[ $mode == --native ]]; then
    rpc=${ERGODIS_RPC:-"$HOME/.cache/ergodis/target/ergodis/release/ergodis-rpc"}
    evolve=${EVOLVE_RUNNER:-"$HOME/.cache/ergodis/target/ergodis-private/debug/hadamard"}
    python3 -B prime_screen.py "$rpc" >"$work/counts.json"
    cmp "$work/counts.json" counts.json
    python3 -B holdout.py "$work/counts.json" "$evolve" "$work/evolve" >"$work/holdout.json"
    cmp "$work/holdout.json" holdout.json
fi
(cd "$root" && "${GP:-gp}" -fq "$here/local.gp") >"$work/local.txt" 2>"$work/gp.err"
test ! -s "$work/gp.err" || { cat "$work/gp.err" >&2; exit 1; }
cmp "$work/local.txt" local.txt
python3 -B graphs.py geometry --gp "${GP:-gp}" --singular "${SINGULAR:-Singular}" >"$work/geometry.json"
cmp "$work/geometry.json" geometry.json
python3 -B prediction.py >"$work/prediction.txt"
cmp "$work/prediction.txt" prediction.txt
cat prediction.txt
