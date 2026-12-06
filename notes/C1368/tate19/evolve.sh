#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
root=$(git rev-parse --show-toplevel)
runner=${EVOLVE_RUNNER:-"$HOME/.cache/ergodis/target/ergodis-private/debug/hadamard"}
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
for name in nodes corners; do
    src=evolve.py; data=native.txt
    if [[ $name == corners ]]; then src=corners-evolve.py; data=corners-native.txt; fi
    python3 -B "$root/notes/C1349/tate29/$src" "$data" "$runner" "$work/$name" >"$work/$name.json"
    if [[ ${1:---check} == --record ]]; then cp "$work/$name.json" "$name-evolve.json"; else cmp "$work/$name.json" "$name-evolve.json"; fi
done
