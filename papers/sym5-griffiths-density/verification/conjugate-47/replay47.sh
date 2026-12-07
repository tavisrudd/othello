#!/usr/bin/env bash
# Regenerate every output of the certificate (47, 40) in a temporary directory and compare
# them byte for byte with the tracked files, including the published list of fixed lines with
# their edge values (fixed-lines-47-40-data.txt.gz, compared after decompression).  Writes nothing here.
# Needs PARI/GP, Singular and Python 3 with NumPy and SymPy, e.g. from the paper root:
#   nix develop "path:$PWD#detector" -c bash verification/conjugate-47/replay47.sh
# About five minutes of wall time (conj.py dominates; the gp runs take under 30 seconds each
# and run in parallel), under 1 GiB of memory.
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
cd "$here"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c SHA256SUMS
for tool in gp Singular; do
  command -v "$tool" >/dev/null || { echo "conjugate-47: $tool required (nix develop .#detector)" >&2; exit 1; }
done
python3 -c 'import numpy, sympy' 2>/dev/null ||
  { echo "conjugate-47: Python with NumPy and SymPy required (nix develop .#detector)" >&2; exit 1; }
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
pids=()
python3 -s conj.py conjugate 47 40 > "$out/conj-47-40.json" & pids+=($!)
for neg in 0 1; do
  for rep in 014532 104523 123450; do
    lout=""; [[ $neg == 0 ]] && lout="LOUT=\"$out/lines-$rep.txt\";"
    (echo "P=47;T=40;REP=\"$rep\";NEG=$neg;OUT=\"$out/fixed-47-40-$neg-$rep.json\";$lout"; cat conjcert.gp) |
      gp -q -s 2G & pids+=($!)
  done
done
(echo "P=47;W=40;OUT=\"$out/conditions-47-40.json\";"; cat conditions.gp) | gp -q
Singular -q smooth47.sing > "$out/smooth47.out"
python3 -s arith47.py > "$out/arith47.json"
python3 -s smooth47.py > "$out/smooth47.json"
for pid in "${pids[@]}"; do wait "$pid"; done
python3 -s solve47.py "$out" > "$out/solve47.json"
python3 -s compare47.py "$out" > "$out/comparison47.json"
for f in arith47.json conditions-47-40.json smooth47.out smooth47.json solve47.json conj-47-40.json comparison47.json \
         fixed-47-40-{0,1}-{014532,104523,123450}.json; do
  cmp "$out/$f" "$f"
done
cat "$out"/lines-{014532,104523,123450}.txt | cmp - <(gzip -dc fixed-lines-47-40-data.txt.gz)
echo "Certificate (47,40) verified: two implementations agree, N = 1, controls passed"
