#!/usr/bin/env bash
# Replay of every computation cited in sym5_griffiths_level3.tex.  Checks the hashes of all inputs, regenerates
# every output into a temporary directory and compares it byte for byte with the shipped file.
# Nothing is written into this directory.  Runs from this directory alone.
# Usage:  nix shell nixpkgs#gap nixpkgs#pari nixpkgs#python3Packages.sympy nixpkgs#gcc --command bash replay.sh
# Tools: GAP, PARI/GP, python3 (with SymPy, or uv on PATH), g++, sha256sum, cmp.
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
for c in gap gp python3 g++ sha256sum cmp; do
  command -v "$c" >/dev/null || { echo "replay.sh: '$c' not on PATH" >&2; exit 1; }
done
if python3 -c "import sympy" 2>/dev/null; then
  py_sympy() { python3 -B "$@"; }
elif command -v uv >/dev/null 2>&1; then
  py_sympy() { uv run --with sympy python3 -B "$@"; }
else
  echo "replay.sh: python3 with sympy (or uv) is required" >&2
  exit 1
fi
(cd rszb-data && sha256sum --quiet -c SHA256SUMS)
(cd level3-inputs && sha256sum --quiet -c SHA256SUMS)
(cd descent && sha256sum --quiet -c SHA256SUMS)
(cd cubic-covers && sha256sum --quiet -c SHA256SUMS)
sha256sum --quiet -c SHA256SUMS
tmp=$(mktemp -d); trap 'rm -rf -- "$tmp"' EXIT
python3 -I extract.py "$tmp/inputs.g"; cmp "$tmp/inputs.g" inputs.g
gap -q --quitonbreak rszb3.g < /dev/null 2>/dev/null | grep -v '^#I' > "$tmp/rszb3.txt"; cmp "$tmp/rszb3.txt" rszb3.txt
gap -q --quitonbreak row2.g < /dev/null 2>/dev/null | grep -v '^#I' > "$tmp/row2.txt"; cmp "$tmp/row2.txt" row2.txt
gp -q row2.gp < /dev/null > "$tmp/row2-gp.txt"; cmp "$tmp/row2-gp.txt" row2-gp.txt
gp -q lettermodel.gp < /dev/null > "$tmp/lettermodel.txt"; cmp "$tmp/lettermodel.txt" lettermodel.txt
gp -q jtest.gp < /dev/null > "$tmp/jtest.txt"; cmp "$tmp/jtest.txt" jtest.txt
gp -q -D parisizemax=2G ysearch.gp < /dev/null > "$tmp/ysearch.txt"; cmp "$tmp/ysearch.txt" ysearch.txt
gp -q lettersearch.gp < /dev/null > "$tmp/lettersearch.txt"; cmp "$tmp/lettersearch.txt" lettersearch.txt

# Descent and H1 bounded sieve
cp -r descent "$tmp/descent"
(cd "$tmp/descent"
  py_sympy verify_twists.py > /dev/null
  py_sympy rank_obstructions.py > /dev/null
  py_sympy verify_mw.py > /dev/null
  py_sympy branch_sieve.py > /dev/null
  python3 -I -B -c "import json; from pathlib import Path; p=Path('results'); a=json.loads((p/'branch_conditions.json').read_text())['allowed']; (p/'branch_filters.txt').write_text(str(len(a))+'\n'+'\n'.join(f'{k} {len(v)} '+' '.join(map(str,v)) for k,v in a.items())+'\n')"
  g++ -O3 -std=c++17 verify_branch.cpp -o verify_branch
  ./verify_branch < results/branch_filters.txt > results/branch_cpp.txt 2>/dev/null
  py_sympy compare_branch.py > /dev/null
)
for f in twists.json rank_obstructions.json mw_certificate.json branch_conditions.json branch_filters.txt branch_sieve.json branch_cpp.txt; do
  cmp "$tmp/descent/results/$f" "descent/results/$f"
done

# Cubic-field elliptic covers
cp -r cubic-covers "$tmp/cubic-covers"
(cd "$tmp/cubic-covers"
  python3 -B rank_bounds.py > /dev/null
  python3 -B dyadic.py > /dev/null
  py_sympy cover_descent.py > /dev/null
)
for f in rank_bounds.json dyadic.json cover_descent.json; do
  cmp "$tmp/cubic-covers/results/$f" "cubic-covers/results/$f"
done

echo "replay: all outputs reproduced"
