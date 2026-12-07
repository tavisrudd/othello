#!/usr/bin/env bash
# C1377 conjugate-marking bundle replay.  Needs Python 3 with NumPy and SymPy on PATH, e.g.
#   cd papers/sym5-griffiths-density && nix develop "path:$PWD#detector" -c \
#       bash ../../notes/C1377/conjugate/replay.sh
# Checks both manifests, regenerates every output in a temporary directory (in parallel; about
# six minutes on twelve cores, under 1 GiB per process), compares byte for byte with the
# tracked files, and reruns the assertions.  Writes nothing here.
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
root=$(cd "$here/../../.." && pwd)
export PYTHONDONTWRITEBYTECODE=1
cd "$here"
sha256sum --quiet -c SHA256SUMS
(cd "$root" && sha256sum --quiet -c "$here/INPUTS.sha256")
python3 -c 'import numpy, sympy' 2>/dev/null ||
  { echo "conjugate: Python with NumPy and SymPy required" >&2; exit 1; }
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
PY=python3 bash runall.sh "$work"
for f in candidates.json sibling.json family.json la_odd.json smoothness.json; do cmp "$work/$f" "$f"; done
while read -r name _; do cmp "$work/out/$name.json" "out/$name.json"; done < runs.txt
python3 check.py "$work" | cmp - summary.json
echo "C1377 conjugate-marking bundle replayed: N = 6 at (47,40), 6 at (53,2), 2 at (53,35), 0 at (47,29); controls passed"
