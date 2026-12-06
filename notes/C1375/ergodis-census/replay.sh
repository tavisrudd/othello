#!/usr/bin/env bash
# Replay the native-Ergodis F_23 curve census. Run inside `nix develop ~/src/ergodis/nix`.
# Usage: bash notes/C1375/ergodis-census/replay.sh NATIVE_ERGODIS_RLIB
set -euo pipefail
if [[ $# -ne 1 || ! -f $1 ]]; then
  printf 'Usage: %s NATIVE_ERGODIS_RLIB\n' "$0" >&2; exit 2
fi
library=$(realpath -- "$1")
cd -- "$(dirname -- "$0")"
sha256sum --check --quiet SHA256SUMS
tmp=$(mktemp -d); trap 'rm -rf -- "$tmp"' EXIT
rustc --edition=2024 -O -C panic=abort -L "dependency=$(dirname -- "$library")" \
  --extern "ergodis=$library" census.rs -o "$tmp/census"
"$tmp/census" | cmp - census.json
echo 'Ergodis F_23 census verified'
