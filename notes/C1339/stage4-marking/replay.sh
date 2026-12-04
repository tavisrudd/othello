#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "$0")"
library=$(realpath -- "${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis-private/debug/deps/libergodis-9c2c036edc8169f1.rlib"}")
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT

rustc --edition=2024 -O -L "dependency=$(dirname -- "$library")" \
  --extern "ergodis=$library" marking.rs -o "$scratch/marking"

case "${1:---check}" in
  --check)
    sha256sum --check --quiet SHA256SUMS
    "$scratch/marking" > "$scratch/certificate"
    cmp certificate.txt "$scratch/certificate"
    ;;
  --generate)
    "$scratch/marking"
    ;;
  *)
    printf 'Usage: %s [--check|--generate]\n' "$0" >&2
    exit 2
    ;;
esac
