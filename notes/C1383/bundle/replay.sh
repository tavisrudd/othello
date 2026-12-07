#!/usr/bin/env bash
# C1383 bundle replay.  From the repository root:
#   nix shell nixpkgs#python3 -c bash notes/C1383/bundle/replay.sh
# Optional routes (skipped with a notice when not provided):
#   ERGODIS_RLIB=/path/to/libergodis.rlib  (inside `nix develop ~/src/ergodis/nix`)
#       rebuilds tuples.rs against Ergodis and compares with tuples.out
#   SINGULAR=/path/to/Singular  replays the C1377 pencil computation (read only)
# Default run: a few seconds.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
python3 model.py | cmp - model.json
python3 tuples.py | cmp - tuples.out
python3 gap1.py | cmp - gap1.json
if [[ -n "${ERGODIS_RLIB:-}" ]]; then
    work=$(mktemp -d); trap 'rm -rf -- "$work"' EXIT
    rustc --edition=2024 -C panic=abort -O -L "dependency=$(dirname "$ERGODIS_RLIB")/deps" \
        -L "dependency=$(dirname "$ERGODIS_RLIB")" --extern "ergodis=$ERGODIS_RLIB" tuples.rs -o "$work/tuples"
    "$work/tuples" | cmp - tuples.out
    echo "Ergodis route replayed"
else
    echo "ERGODIS_RLIB not set: Ergodis route not replayed"
fi
if [[ -n "${SINGULAR:-}" ]]; then
    (cd ../../C1377/compute && python3 pencil.py | "$SINGULAR" -q 2>&1 | cmp - pencil.out)
    echo "C1377 pencil replayed"
else
    echo "SINGULAR not set: C1377 pencil not replayed"
fi
echo "C1383 bundle replayed"
