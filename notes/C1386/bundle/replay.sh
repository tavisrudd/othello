#!/usr/bin/env bash
# C1386 bundle replay.  From the repository root:
#   nix shell nixpkgs#python3 -c bash notes/C1386/bundle/replay.sh
# Optional route (skipped with a notice when not provided):
#   ERGODIS_RLIB=/path/to/libergodis.rlib  (inside `nix develop ~/src/ergodis/nix`; Ergodis built
#       with `cargo build --release --lib -p ergodis`, thin LTO) rebuilds genera.rs against
#       Ergodis and compares with genera.out
# Default run: under one second.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
python3 genera.py | cmp - genera.out
python3 checks.py | cmp - checks.json
if [[ -n "${ERGODIS_RLIB:-}" ]]; then
    work=$(mktemp -d); trap 'rm -rf -- "$work"' EXIT
    rustc --edition=2024 -C panic=abort -C lto=thin -O -L "dependency=$(dirname "$ERGODIS_RLIB")/deps" \
        -L "dependency=$(dirname "$ERGODIS_RLIB")" --extern "ergodis=$ERGODIS_RLIB" genera.rs -o "$work/genera"
    "$work/genera" | cmp - genera.out
    echo "Ergodis route replayed"
else
    echo "ERGODIS_RLIB not set: Ergodis route not replayed"
fi
echo "C1386 bundle replayed"
