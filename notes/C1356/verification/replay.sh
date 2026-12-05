#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
mode=${1:---check}
[[ "$mode" == --check || "$mode" == --native ]] || exit 2
ulimit -v 4194304
sha256sum --quiet --strict -c SHA256SUMS
# The published manuscript develops the Stage 1 passage in place.
# Read its inputs at the accepted snapshot so later revisions remain replayable.
snapshot=65c01862c3d47d97d8cfa1c9849d06934b8610d3
while read -r digest path; do
    git cat-file blob "$snapshot:./$path" | sha256sum --check --status <(printf '%s  -\n' "$digest") || {
        printf 'Stage 1 source hash mismatch: %s\n' "$path" >&2
        exit 1
    }
done < input-SHA256SUMS
work=$(mktemp -d "$PWD/.replay.XXXXXX")
trap 'rm -rf -- "$work"' EXIT
if [[ "$mode" == --native ]]; then
    artifact_dir="${XDG_CACHE_HOME:-$HOME/.cache}/ergodis/target/ergodis-private/debug"
    export ERGODIS_RLIB="${ERGODIS_RLIB:-$artifact_dir/deps/libergodis-9c2c036edc8169f1.rlib}"
    export EVOLVE_RUNNER="${EVOLVE_RUNNER:-$artifact_dir/hadamard}"
    source ./native-env.sh
    timeout 120 rustc --edition=2024 -O native.rs --extern "ergodis=$ERGODIS_RLIB" -L "dependency=$(dirname -- "$ERGODIS_RLIB")" -o "$work/native"
    "$work/native" > "$work/native.txt"
    cmp native.txt "$work/native.txt"
    python3 -B evolve.py "$work/native.txt" "$EVOLVE_RUNNER" "$work/evolve" > "$work/evolve.json"
    cmp evolve.json "$work/evolve.json"
fi
python3 -B check.py > "$work/check.txt"
cmp check.txt "$work/check.txt"
cat "$work/check.txt"
