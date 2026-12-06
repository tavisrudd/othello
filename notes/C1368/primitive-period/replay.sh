#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
sha256sum --strict --quiet -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
python3 -B period.py > "$tmp/period.txt"
cmp period.txt "$tmp/period.txt"
"${GP:-gp}" -fq verify.gp > "$tmp/pari.txt" 2>"$tmp/gp-errors"
test ! -s "$tmp/gp-errors"
cmp pari.txt "$tmp/pari.txt"
