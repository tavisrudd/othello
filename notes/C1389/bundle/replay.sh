#!/usr/bin/env bash
# C1389 stage 0 replay. Run from ~/src/othello: bash notes/C1389/bundle/replay.sh
set -euo pipefail
B=notes/C1389/bundle
SAGE=${SAGE:-/nix/store/7594pr939v71kxjc5a2dllhf5xni5jrx-sage-10.9/bin/sage}
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
(cd "$B" && sha256sum -c SHA256SUMS)
"$SAGE" "$B/twisted_shadow.sage" 2,3,7 3,5,11,13,17,19,23 "$TMP/twisted_shadow.json" > "$TMP/run.log"
cmp "$TMP/twisted_shadow.json" "$B/twisted_shadow.json"
"$SAGE" "$B/bst_curve_check.sage" > "$TMP/bst.out"
cmp "$TMP/bst.out" "$B/bst_curve_check.out"
echo "C1389 replay: OK"
