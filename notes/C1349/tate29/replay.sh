#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
mode=${1:---check}
[[ "$mode" == --check || "$mode" == --native ]] || exit 2
ulimit -v 4194304
sha256sum --quiet --strict -c SHA256SUMS
# Verify source bytes at the accepted paper revision, independent of live edits.
snapshot=36fd39db5374ee1964a9fb2254f9b3b8263d18b5
while read -r digest path; do
    git cat-file blob "$snapshot:./$path" | sha256sum --check --status <(printf '%s  -\n' "$digest") || {
        printf 'Accepted input hash mismatch: %s\n' "$path" >&2
        exit 1
    }
done < snapshot-SHA256SUMS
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
cat "$work/check.txt"
bash corners.sh "$mode"
