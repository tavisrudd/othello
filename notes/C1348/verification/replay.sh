#!/usr/bin/env bash
# From the Othello root: nix develop ~/src/ergodis/nix -c bash notes/C1348/verification/replay.sh
set -euo pipefail
cd "$(dirname "$0")/../../.."
export PYTHONDONTWRITEBYTECODE=1
packet=notes/C1348/verification
(cd "$packet" && sha256sum --strict --quiet -c SHA256SUMS)
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
driver=notes/C1339/inertia-at-11/native.rs
# Use ERGODIS_RLIB if given; otherwise the newest cached Ergodis rlib that links
# (the hash pinned by C1346 no longer links on this host, 2026-12-05).
deps="$HOME/.cache/ergodis/target/ergodis/debug/deps"
candidates=${ERGODIS_RLIB:-$(ls -t "$deps"/libergodis-*.rlib)}
lib=
for c in $candidates; do
  if rustc --edition=2024 -C panic=abort -L "dependency=$(dirname "$c")" --extern "ergodis=$c" \
       "$driver" -o "$work/rank" 2>/dev/null; then lib=$c; break; fi
done
[ -n "$lib" ] || { echo "no linkable Ergodis rlib" >&2; exit 1; }
export ERGODIS_RLIB=$lib
python3 "$packet/check.py" "$work/rank" | diff -u "$packet/certificate.txt" -
echo "C1348 replay OK"
