#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
root=$(git rev-parse --show-toplevel)
sha256sum --strict --quiet -c SHA256SUMS
(cd "$root" && sha256sum --strict --quiet -c notes/C1368/forecast-cutoff/inputs.sha256)
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
for script in estimate shards; do
    python3 -B "$script.py" > "$tmp/$script.json"
    cmp "$script.json" "$tmp/$script.json"
done
