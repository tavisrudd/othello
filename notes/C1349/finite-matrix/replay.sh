#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
mode=${1:---check}
[[ "$mode" == --check || "$mode" == --native ]] || exit 2
ulimit -v 4194304
sha256sum --quiet --strict -c SHA256SUMS
revision=e8bd9107ba76e30155bb455e93e3116f203fe0d3
while read -r digest path; do
    git cat-file blob "$revision:$path" | sha256sum --check --status <(printf '%s  -\n' "$digest") || {
        printf 'Source hash mismatch for %s\n' "$path" >&2
        exit 1
    }
done < source-SHA256SUMS
validator=../height-routing/native-env.sh
cmp "$validator" <(git cat-file blob "$revision:notes/C1349/height-routing/native-env.sh")
work=$(mktemp -d "$PWD/.replay.XXXXXX")
trap 'rm -rf -- "$work"' EXIT
if [[ "$mode" == --native ]]; then
    artifact_dir="${XDG_CACHE_HOME:-$HOME/.cache}/ergodis/target/ergodis-private/debug"
    export ERGODIS_RLIB="${ERGODIS_RLIB:-$artifact_dir/deps/libergodis-9c2c036edc8169f1.rlib}"
    export EVOLVE_RUNNER="${EVOLVE_RUNNER:-$artifact_dir/hadamard}"
    source "$validator"
    timeout 120 rustc --edition=2024 -O -C overflow-checks=on probes.rs \
        --extern "ergodis=$ERGODIS_RLIB" -L "dependency=$(dirname -- "$ERGODIS_RLIB")" -o "$work/probes"
    "$work/probes" > "$work/probes.txt"
    cmp probes.txt "$work/probes.txt"
    python3 -B probes-evolve.py "$work/probes.txt" "$EVOLVE_RUNNER" "$work/evolve" > "$work/evolve.json"
    cmp probes-evolve.json "$work/evolve.json"
fi
bash support-replay.sh "$mode"
python3 -B matrix.py > "$work/matrix.json"
cmp matrix.json "$work/matrix.json"
printf '%s\n' 'PASS: both parameter circles, deck controls and all four local matrix rows.'
