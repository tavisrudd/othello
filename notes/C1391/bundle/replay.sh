#!/usr/bin/env bash
# C1391 bundle replay: check SHA256SUMS (and upstream-detector-23.sha256 when in the
# monorepo), regenerate every output in a temporary directory and compare byte for byte
# with the tracked files.  Writes nothing here.
# From the repository root:
#   nix develop "path:$PWD/papers/sym5-griffiths-density#detector" -c bash notes/C1391/bundle/replay.sh
# Pass --quick to skip the regression run at (23, 7, 9) and the l = 43 run.
# About ten minutes per cert.py run and ~1-2 minutes per second_enum.py run at p = 37
# (~28 minutes in all) on one core, under 1 GiB of memory.
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
cd "$here"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c SHA256SUMS
upstream="$here/../../../papers/sym5-griffiths-density/verification"
if [ -d "$upstream" ]; then
  (cd "$upstream" && sha256sum --quiet -c "$here/upstream-detector-23.sha256")
fi
python3 -c 'import numpy, sympy' 2>/dev/null ||
  { echo "C1391: Python with NumPy and SymPy required (the detector shell)" >&2; exit 1; }
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
python3 -s search.py > "$out/search.json"
cmp "$out/search.json" search.json
runs="37:31:3"
[ "${1:-}" = "--quick" ] || runs="$runs 37:43:30 23:7:9"
for r in $runs; do
  IFS=: read -r p l w <<< "$r"
  python3 -s cert.py "$p" "$l" "$w" > "$out/cert-$p-$l-$w.json"
  cmp "$out/cert-$p-$l-$w.json" "cert-$p-$l-$w.json"
  python3 -I -B second_enum.py "$p" "$l" "$w" "cert-$p-$l-$w.json" > "$out/second-enum-$p-$l-$w.json"
  cmp "$out/second-enum-$p-$l-$w.json" "second-enum-$p-$l-$w.json"
  CERT_ELL=$l python3 -s value_replay.py "cert-$p-$l-$w.json" > "$out/replay-$p-$l-$w.json"
  cmp "$out/replay-$p-$l-$w.json" "replay-$p-$l-$w.json"
done
echo "C1391 bundle verified: runs $runs reproduce byte for byte, all checks exit 0"
