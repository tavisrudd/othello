#!/usr/bin/env bash
# Run from the Othello root, with PARI/GP, Ergodis and jq on PATH.
set -euo pipefail

packet=notes/C1311/one-edge-transport
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
gp -fq -s 256M "$packet.gp" | cmp - "$packet.json"
C1311_EDGE_RANKS=1 gp -fq -s 256M "$packet.gp" > "$work/jobs"
count=0
while IFS= read -r job; do
    expected=$(jq -er '.expected' <<< "$job")
    jq -c '.input' <<< "$job" > "$work/input"
    actual=$(ergodis binary-linear-distance --input "$work/input" | jq -er '.rank')
    if [[ $actual != "$expected" ]]; then
        label=$(jq -r '.label' "$work/input")
        echo "$label expected rank $expected, obtained $actual" >&2
        exit 1
    fi
    count=$((count + 1))
done < "$work/jobs"
[[ $count == 53 ]]
echo "22 vertices and $count Ergodis rank checks verified."
