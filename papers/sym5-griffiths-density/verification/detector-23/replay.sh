#!/usr/bin/env bash
# Independent evaluation of Lambda_23(cl B) and the finite checks of the appendix
# "The certificate at 23": regenerate all five outputs in a temporary
# directory and compare them byte for byte with the tracked files.  Writes nothing here.
# Needs Python 3 with NumPy and SymPy, e.g. from the paper root:
#   nix develop "path:$PWD#detector" -c bash verification/detector-23/replay.sh
# About six minutes on one core, under 1 GiB of memory.
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
cd "$here"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c SHA256SUMS
python3 -c 'import numpy, sympy' 2>/dev/null ||
  { echo "detector-23: Python with NumPy and SymPy required (nix develop .#detector)" >&2; exit 1; }
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
python3 -s identities.py > "$out/identities.json"
python3 -s smoothness.py > "$out/smoothness.json"
python3 -s run.py > "$out/results.json"
python3 -s compare.py "$out/results.json" > "$out/comparison.json"
python3 -s certificate.py > "$out/certificate.json"
for f in identities.json smoothness.json results.json comparison.json certificate.json; do
  cmp "$out/$f" "$f"
done
echo "Independent evaluation at 23 verified: Lambda_23(cl B) = (0,6), all controls passed; certificate checks N_3 = N_-3 = 5"
