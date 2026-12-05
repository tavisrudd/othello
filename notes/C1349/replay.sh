#!/usr/bin/env bash
# From the Othello repository root, inside nix develop ~/src/ergodis/nix.
set -euo pipefail
here=notes/C1349
: "${GP:=gp}" "${SYMPOW:=sympow}"
: "${ERGODIS_RLIB:=$HOME/.cache/ergodis/target/ergodis-private/release/deps/libergodis-15be12ebd2d8da63.rlib}"
export GP SYMPOW ERGODIS_RLIB
sha256sum -c "$here/SHA256SUMS"
(cd "$here/scan" && sha256sum -c SHA256SUMS)
sha256sum -c "$here/analytic/SHA256SUMS" "$here/control/lead-screen.sha256"
python3 "$here/scan/replay.py" --gp "$GP" --ergodis-rlib "$ERGODIS_RLIB" --check
bash "$here/analytic/replay.sh" | diff -u "$here/analytic/costs.txt" -
for name in progression lead-screen; do
    "$GP" -fq "$here/control/$name.gp" </dev/null 2>&1 | diff -u "$here/control/$name.txt" -
done
bash "$here/transfer/replay.sh" | diff -u "$here/transfer/ranking.txt" -
