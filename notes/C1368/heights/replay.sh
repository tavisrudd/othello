#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
root=$(git rev-parse --show-toplevel)
mode=${1:---check}
[[ $mode == --check || $mode == --native ]]
for bundle in . ../tate19 ../primitive-period; do
    (cd "$bundle" && sha256sum --strict --quiet -c SHA256SUMS)
done
(cd "$root" && sha256sum --strict --quiet -c notes/C1368/heights/input-SHA256SUMS)
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
(cd "$root/notes/C1349/arch-transport" && python3 -B inputs.py "$tmp")
python3 -B matrix.py >"$tmp/finite.json"
cmp matrix.json "$tmp/finite.json"
python3 -B check.py "$tmp"
python3 -B ../primitive-period/period.py >"$tmp/period.txt"
cmp ../primitive-period/period.txt "$tmp/period.txt"
if [[ $mode == --native ]]; then
    bash native.sh --check
    bash ../tate19/replay-native.sh
    bash ../tate19/evolve.sh --check
fi
