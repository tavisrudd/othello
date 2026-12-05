#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
if [[ ${1:-} == --native ]]; then
  : "${ERGODIS_RLIB:?set ERGODIS_RLIB to a compatible libergodis rlib}"
  : "${EVOLVE_RUNNER:?set EVOLVE_RUNNER to the hadamard executable}"
  rustc --edition=2024 -C panic=abort -L "dependency=$(dirname "$ERGODIS_RLIB")" --extern "ergodis=$ERGODIS_RLIB" native.rs -o "$work/native"
  python3 rank.py --native "$work/native" > "$work/native.txt"
  cmp ranks.txt "$work/native.txt"
  python3 evolve.py "$EVOLVE_RUNNER" > "$work/evolve.txt"
  cmp evolve.txt "$work/evolve.txt"
fi
python3 rank.py > "$work/python.txt"
cmp ranks.txt "$work/python.txt"
python3 identities.py > "$work/identities.txt"
cmp identities.txt "$work/identities.txt"
sha256sum --strict -c SHA256SUMS
