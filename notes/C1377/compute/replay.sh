#!/usr/bin/env bash
# C1377 red-team bundle replay.  From the repository root:
#   bash notes/C1377/compute/replay.sh
# Optional routes (skipped with a notice when the tool is not provided):
#   SINGULAR=/path/to/Singular           singular members of the cubic pencil
#   ERGODIS_RLIB=/path/to/libergodis.rlib (inside `nix develop ~/src/ergodis/nix`)
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
python3 genus.py | cmp - genus.json
python3 genus.py --table --direct | cmp - orbits.txt
if [[ -n "${SINGULAR:-}" ]]; then
    python3 pencil.py | "$SINGULAR" -q 2>&1 | cmp - pencil.out
else
    echo "SINGULAR not set: pencil.out not regenerated"
fi
if [[ -n "${ERGODIS_RLIB:-}" ]]; then
    rustc --edition=2024 -C panic=abort -O -L "dependency=$(dirname "$ERGODIS_RLIB")" \
        --extern "ergodis=$ERGODIS_RLIB" orbits.rs -o "$work/orbits"
    "$work/orbits" | cmp - orbits.txt
else
    echo "ERGODIS_RLIB not set: Ergodis orbit route not replayed"
fi
echo "C1377 bundle replayed"
