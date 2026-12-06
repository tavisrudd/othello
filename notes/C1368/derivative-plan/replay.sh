#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
sha256sum --strict --quiet -c SHA256SUMS
root=$(git rev-parse --show-toplevel)
(cd "$root" && sha256sum --strict --quiet -c notes/C1368/derivative-plan/input-SHA256SUMS)
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
"${GP:-gp}" -fq local.gp >"$tmp/local" 2>"$tmp/gp-errors"
test ! -s "$tmp/gp-errors"
cmp sym5.local "$tmp/local"
bash tails.sh >"$tmp/tails"
cmp tails.txt "$tmp/tails"
python3 -B scale.py >"$tmp/bands"
cmp bands.json "$tmp/bands"
