#!/usr/bin/env bash
set -euo pipefail
mode=${1:---check}
if [[ $# -ne 2 || ! -f $2 ]]; then
  printf 'Usage: %s {--check|--generate} NATIVE_ERGODIS_RLIB\n' "$0" >&2
  exit 2
fi
library=$(realpath -- "$2")
cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
rustc --edition=2024 -O -C panic=abort -L "dependency=$(dirname -- "$library")" \
  --extern "ergodis=$library" control.rs -o "$tmp/control"
case "$mode" in
  --check)
    sha256sum --check control.sha256
    "$tmp/control" > "$tmp/control.json"
    cmp control.json "$tmp/control.json"
    ;;
  --generate) "$tmp/control" ;;
  *) printf 'Unknown mode: %s\n' "$mode" >&2; exit 2 ;;
esac
