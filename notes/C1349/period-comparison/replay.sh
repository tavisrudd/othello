#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
mode=${1:---check}
[[ "$mode" == --check || "$mode" == --native || "$mode" == --pari ]] || exit 2
ulimit -v 4194304
sha256sum --quiet --strict -c SHA256SUMS
sha256sum --quiet --strict -c input-SHA256SUMS
work=$(mktemp -d "$PWD/.replay.XXXXXX")
trap 'rm -rf -- "$work"' EXIT
if [[ "$mode" == --native ]]; then
    artifact_dir="${XDG_CACHE_HOME:-$HOME/.cache}/ergodis/target/ergodis-private/debug"
    export ERGODIS_RLIB="${ERGODIS_RLIB:-$artifact_dir/deps/libergodis-9c2c036edc8169f1.rlib}"
    export EVOLVE_RUNNER="${EVOLVE_RUNNER:-$artifact_dir/hadamard}"
    source ../height-routing/native-env.sh
    timeout 120 rustc --edition=2024 -O -C overflow-checks=on native.rs --extern "ergodis=$ERGODIS_RLIB" -L "dependency=$(dirname -- "$ERGODIS_RLIB")" -o "$work/native"
    "$work/native" > "$work/native.txt"
    cmp native.txt "$work/native.txt"
    python3 -B evolve.py "$work/native.txt" "$EVOLVE_RUNNER" "$work/evolve" > "$work/evolve.json"
    cmp evolve.json "$work/evolve.json"
fi
python3 -B check.py > "$work/check.txt"
cmp check.txt "$work/check.txt"
git cat-file blob 4ed2e72e4:papers/sym5-fano-heights/verification/arithmetic/tate-minors.py > "$work/tate-minors.py"
(cd "$work" && sha256sum --quiet --strict -c ../source-SHA256SUMS)
python3 -B invariants.py "$work/tate-minors.py" > "$work/invariants.txt"
cmp invariants.txt "$work/invariants.txt"
python3 -B comparison.py > "$work/comparison.json"
cmp comparison.json "$work/comparison.json"
if [[ "$mode" == --pari ]]; then
    timeout 90 "${GP:-gp}" -fq local.gp > "$work/local.txt"
    cmp local.txt "$work/local.txt"
fi
echo "PASS: period, local factors and bounded comparison."
