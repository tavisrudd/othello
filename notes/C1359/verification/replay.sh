#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
mode=${1:---check}
[[ "$mode" == --check || "$mode" == --native ]] || exit 2
sha256sum --strict --quiet -c SHA256SUMS
snapshot=892135c5b736143834784b144e51ac91d5626b81
while read -r digest path; do
    computed=$(git cat-file blob "$snapshot:$path" | sha256sum)
    [[ "${computed%% *}" == "$digest" ]] || { echo "Source hash mismatch for $path" >&2; exit 1; }
done < input-SHA256SUMS
if [[ "$mode" == --native ]]; then
    work=$(mktemp -d)
    trap 'rm -rf -- "$work"' EXIT
    bash run-native.sh "$work"
    cmp local.csv "$work/local.csv"
    cmp evolve.json "$work/evolve.json"
fi
python3 -B check.py
