#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
if [[ ${1:-} == --native ]]; then
  : "${ERGODIS_RLIB:?set ERGODIS_RLIB to a compatible libergodis rlib}"
  : "${EVOLVE_RUNNER:?set EVOLVE_RUNNER to the hadamard executable}"
  compiler=$(rustc -vV)
  [[ "$compiler" == *"release: 1.95.0"* && "$compiler" == *"commit-hash: 59807616e1fa2540724bfbac14d7976d7e4a3860"* ]] || { echo 'Rust compiler mismatch.' >&2; exit 1; }
  test -f "$ERGODIS_RLIB" && [[ $(sha256sum < "$ERGODIS_RLIB") == 'cd9e65e82ab14d1a6773664e99f6697fd2d783680879dde06082c4b4bc45f091  -' ]] || { echo 'Ergodis rlib SHA-256 mismatch.' >&2; exit 1; }
  test -f "$EVOLVE_RUNNER" && [[ $(sha256sum < "$EVOLVE_RUNNER") == '0242c6dc70799ac70f67892cd0a850b1f174b54492a571881ac6a7e7bf05aae6  -' ]] || { echo 'Evolve runner SHA-256 mismatch.' >&2; exit 1; }
  rustc --edition=2024 -C panic=abort -L "dependency=$(dirname "$ERGODIS_RLIB")" --extern "ergodis=$ERGODIS_RLIB" native.rs -o "$work/native"
  python3 rank.py --native "$work/native" > "$work/native.txt"
  cmp ranks.txt "$work/native.txt"
  python3 evolve.py "$EVOLVE_RUNNER" "$work/native.txt" > "$work/evolve.txt"
  cmp evolve.txt "$work/evolve.txt"
fi
python3 rank.py > "$work/python.txt"
cmp ranks.txt "$work/python.txt"
python3 identities.py > "$work/identities.txt"
cmp identities.txt "$work/identities.txt"
sha256sum --strict -c SHA256SUMS
