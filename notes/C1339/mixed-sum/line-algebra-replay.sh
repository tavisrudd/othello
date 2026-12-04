#!/usr/bin/env bash
set -euo pipefail
if [[ $# -ne 2 || ! -f $2 || ( $1 != --check && $1 != --generate ) ]]; then
  printf 'Usage: %s {--check|--generate} NATIVE_ERGODIS_RLIB\n' "$0" >&2
  exit 2
fi
library=$(realpath -- "$2")
cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
rustc --edition=2024 -O -C panic=abort -L "dependency=$(dirname -- "$library")" \
  --extern "ergodis=$library" line-algebra.rs -o "$tmp/line-algebra"
case "$1" in
  --check)
    sha256sum --check line-algebra.sha256
    "$tmp/line-algebra" > "$tmp/out"
    cmp line-algebra.out "$tmp/out"
    ;;
  --generate) "$tmp/line-algebra" ;;
esac
