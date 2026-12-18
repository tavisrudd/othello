#!/usr/bin/env bash
# Regenerate every output of the certificate (53, 2) in a temporary directory and compare
# them byte for byte with the tracked files, including the published list of fixed lines with
# their edge values (fixed-lines-53-2-data.txt.gz, compared after decompression).  Writes nothing here.
# Needs PARI/GP, Singular and Python 3 with NumPy and SymPy, e.g. from the paper root:
#   nix develop "path:$PWD#detector" -c bash verification/conjugate-53/replay53.sh
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
cd "$here"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c SHA256SUMS
for tool in gp Singular; do
  command -v "$tool" >/dev/null || { echo "conjugate-53: $tool required (nix develop .#detector)" >&2; exit 1; }
done
python3 -c 'import numpy, sympy' 2>/dev/null ||
  { echo "conjugate-53: Python with NumPy and SymPy required (nix develop .#detector)" >&2; exit 1; }
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
pids=()
python3 -s conj.py conjugate 53 2 > "$out/conj-53-2.json" & pids+=($!)
for neg in 0 1; do
  for rep in 014532 104523 123450; do
    lout=""; [[ $neg == 0 ]] && lout="LOUT=\"$out/lines-$rep.txt\";"
    (echo "P=53;T=2;REP=\"$rep\";NEG=$neg;OUT=\"$out/fixed-53-2-$neg-$rep.json\";$lout"; cat conjcert.gp) |
      gp -q -s 2G & pids+=($!)
  done
done
(echo "P=53;W=2;OUT=\"$out/conditions-53-2.json\";"; cat conditions.gp) | gp -q
Singular -q smooth53.sing > "$out/smooth53.out"
python3 -s arith53.py > "$out/arith53.json"
python3 -s smooth53.py > "$out/smooth53.json"
for pid in "${pids[@]}"; do wait "$pid"; done
python3 -s solve53.py "$out" > "$out/solve53.json"
python3 -s compare53.py "$out" > "$out/comparison53.json"
for f in arith53.json conditions-53-2.json smooth53.out smooth53.json solve53.json conj-53-2.json comparison53.json \
         fixed-53-2-{0,1}-{014532,104523,123450}.json; do
  cmp "$out/$f" "$f"
done
cat "$out"/lines-{014532,104523,123450}.txt | cmp - <(gzip -dc fixed-lines-53-2-data.txt.gz)
echo "Certificate (53,2) verified: two implementations agree, N = 6, controls passed"
