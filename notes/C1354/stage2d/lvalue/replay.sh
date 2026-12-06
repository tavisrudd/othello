#!/usr/bin/env bash
# C1354 Stage 2d task 1 replay. Run from this directory.
#   bash replay.sh pari     # 100-digit PARI/GP values (about 10 s, 150 MiB)
#   bash replay.sh ergodis  # certified enclosure + replay check (about 4 min, 50 MiB)
# ergodis needs ERGODIS_TOOLS (FLINT-enabled ergodis-tools, ergodis-private 54d6aaf3d,
# SHA-256 9f88ee90...148dd) and LD_LIBRARY_PATH with FLINT 3.6.0.
set -euo pipefail
case "${1:?pari or ergodis}" in
  pari) nix shell nixpkgs#pari --command gp -q lvalue.gp </dev/null | diff - lvalue.out && echo "pari: identical" ;;
  ergodis)
    bin=${ERGODIS_TOOLS:?set ERGODIS_TOOLS}
    args=(--curve 1,1,0,1,0 --local sym3.local --cutoff 100000 --twice-s 4
          --derivative-order 2 --smoothing 1 --bits 6 --threads 8)
    "$bin" symmetric-power-l check "${args[@]}" --certificate "$PWD/sym3.cert" --verify-traces | tail -5 ;;
esac
