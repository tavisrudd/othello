#!/usr/bin/env bash
# C1378 replay.  From the repository root:
#   nix shell nixpkgs#pari nixpkgs#singular nixpkgs#python3 -c bash notes/C1378/bundle/replay.sh
# Checks SHA256SUMS, regenerates every output in a temporary directory and compares byte for
# byte with out/.  Needs gp (PARI/GP 2.17), Singular 4.4 and python3 (standard library only).
# JOBS sets the number of parallel gp processes (default 8).  Measured: 14 minutes of wall
# time with JOBS=16 (162 CPU-minutes); the longest single gp process takes 147 s alone and
# 35 MiB.
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
here=$(cd "$(dirname "$0")" && pwd)
cd "$here"
sha256sum -c --quiet SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
(echo "PMAX=110;"; cat candidates.gp) | gp -q > "$tmp/candidates.txt"
cmp "$tmp/candidates.txt" out/candidates.txt
bash runall.sh "$tmp"
python3 solve_all.py "$tmp"
python3 la.py spans > "$tmp/spans.json"
python3 la.py shapes > "$tmp/shapes.json"
for a in "47 40" "47 29" "53 2" "53 35"; do
  set -- $a
  (echo "P=$1;W=$2;OUT=\"$tmp/conditions-$1-$2.json\";"; cat conditions.gp) | gp -q
done
(echo "PLIST=primes([11,200]);NS=6;NP=4;OUT=\"$tmp/swap.json\";"; cat swap.gp) | gp -q -s 1G
gp -q -s 1G < identities.gp > "$tmp/identities.txt"
Singular -q smooth.sing > "$tmp/smooth.txt"
python3 check.py "$tmp" > "$tmp/check.json"
diff -r "$tmp" out
echo "C1378 replay: all outputs identical"
