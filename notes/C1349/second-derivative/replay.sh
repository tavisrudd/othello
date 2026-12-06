#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
cd "$here"
bin=${ERGODIS_TOOLS:-ergodis-tools}
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT

# Normalize only timings and the writer's destination, preserving native evidence.
normalize() {
    LC_ALL=C sed -E -e '/^seconds mesh=/d' \
        -e 's|^certificate=.* bytes=|certificate=direct.cert bytes=|' \
        -e '/^traces_proved=/s/ seconds=[0-9]+\.[0-9]+$//'
}

case "${1:---check}" in
    --check)
        sha256sum --quiet -c SHA256SUMS
        while read -r bytes name; do
            test "$(wc -c < "$name")" -eq "$bytes"
        done < BYTES
        for pair in 'refine.py refined.json' 'check-direct.py direct.json' 'check-cutoffs.py cutoffs.json'; do
            read -r script result <<< "$pair"
            python3 "$script" > "$tmp/actual.json"
            cmp "$result" "$tmp/actual.json"
        done
        printf '%s\n' 'Checksums, sizes, dense endpoints, three cutoff brackets and bounded recognition verified.'
        ;;
    --tails)
        "$bin" symmetric-power-l tail --curve 0,0,0,-3024,-26136 --local sym5.local \
            --cutoff 10000000000 --derivative-order 2 --cutoffs \
            10000000000 13900000000 14000000000 14500000000 14600000000 \
            15000000000 65000000000 66000000000 235000000000 236000000000 > "$tmp/tails.txt"
        cmp tails.txt "$tmp/tails.txt"
        ;;
    --value)
        bash production.sh value "$tmp/direct.cert" | normalize > "$tmp/value.txt"
        cmp direct.cert "$tmp/direct.cert"
        cmp value_native.txt "$tmp/value.txt"
        ;;
    --traces)
        bash production.sh check "$here/direct.cert" | normalize > "$tmp/check.txt"
        cmp check_native.txt "$tmp/check.txt"
        ;;
    --normalize)
        normalize
        ;;
    *) echo 'Use --check, --tails, --value or --traces.' >&2; exit 2 ;;
esac
