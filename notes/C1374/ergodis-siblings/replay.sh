#!/usr/bin/env bash
# Replay the native-Ergodis sibling counts. Run inside `nix develop ~/src/ergodis/nix`.
# Usage: bash notes/C1374/ergodis-siblings/replay.sh NATIVE_ERGODIS_RLIB
set -euo pipefail
if [[ $# -ne 1 || ! -f $1 ]]; then
  printf 'Usage: %s NATIVE_ERGODIS_RLIB\n' "$0" >&2; exit 2
fi
library=$(realpath -- "$1")
cd -- "$(dirname -- "$0")"
sha256sum --check --quiet SHA256SUMS
tmp=$(mktemp -d); trap 'rm -rf -- "$tmp"' EXIT
rustc --edition=2024 -O -C panic=abort -L "dependency=$(dirname -- "$library")" \
  --extern "ergodis=$library" siblings.rs -o "$tmp/siblings"
"$tmp/siblings" | cmp - siblings.json
echo 'Ergodis sibling counts verified'
