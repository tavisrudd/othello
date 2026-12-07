#!/usr/bin/env bash
# C1383 bundle replay.  From the repository root:
#   nix shell nixpkgs#python3 nixpkgs#pari -c bash notes/C1383/bundle/replay.sh
# Optional routes (skipped with a notice when not provided):
#   ERGODIS_RLIB=/path/to/libergodis.rlib  (inside `nix develop ~/src/ergodis/nix`)
#       rebuilds tuples.rs against Ergodis and compares with tuples.out
#   SINGULAR=/path/to/Singular  replays the C1377 pencil computation (read only)
#   GAP=/path/to/gap  replays C1381's jline2.g (read only; about 2-3 minutes) against
#       C1381's jline2.out, the source of the avoider genera of torsor.md section 7.1
# Default run: about ten seconds.  The pinned hash below is C1381's tracked jline2.out.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
echo "21c2745cf59813be3ad670704fa3463880d9cf70a3f90181d63807b4a6353a74  ../../C1381/bundle/jline2.out" \
    | sha256sum -c --quiet -
python3 model.py | cmp - model.json
python3 tuples.py | cmp - tuples.out
python3 gap1.py | cmp - gap1.json
python3 checks.py | cmp - checks.json
gp -q identities.gp | cmp - identities.out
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
if [[ -n "${GAP:-}" ]]; then
    (cd ../../C1381/bundle && "$GAP" -q jline2.g 2>&1 | grep -v '^#I' | cmp - jline2.out)
    echo "C1381 jline2.g replayed"
else
    echo "GAP not set: C1381 jline2.g not replayed"
fi
echo "C1383 bundle replayed"
