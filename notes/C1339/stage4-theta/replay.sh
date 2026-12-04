#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
library=$(realpath -- "${ERGODIS_RLIB:-$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib}")
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
rustc --edition=2024 -O -L "dependency=$(dirname -- "$library")" \
  --extern "ergodis=$library" skew.rs -o "$tmp/skew"
case "${1:---check}" in
  --generate) "$tmp/skew" ;;
  --check)
    sha256sum --check SHA256SUMS
    "$tmp/skew" > "$tmp/skew.json"
    cmp skew.json "$tmp/skew.json"
    ;;
  *) exit 2 ;;
esac
