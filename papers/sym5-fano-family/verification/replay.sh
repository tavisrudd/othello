#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
export PYTHONDONTWRITEBYTECODE=1
case "${1:---check}" in
 --check)
  sha256sum --strict --quiet -c SHA256SUMS
  bash family-transfer/replay.sh
  bash progression-inputs/replay.sh --check
  bash family-graphs/replay.sh check
  python3 seed-inputs.py | cmp - seed-inputs.txt
  python3 -I cm-exclusion.py | cmp - cm-exclusion.txt
  python3 -I fricke-hauptmodul.py | cmp - fricke-hauptmodul.txt
  python3 -I zline-twist.py | cmp - zline-twist.txt
  gp -q root-numbers/symbolic.gp </dev/null >/dev/null
  python3 -I root-numbers/run.py --gp gp --prefix 100
  bash fibre-9-5/graphs/replay.sh check
  gp -q fibre-9-5/invariants.gp </dev/null | cmp - fibre-9-5/invariants.txt
  (cd fibre-9-5/lvalue && gp -q local.gp </dev/null >/dev/null 2>&1 && sha256sum --strict --quiet -c SHA256SUMS)
  ;;
 --graphs-full) bash family-graphs/replay.sh all ;;
 --root-numbers-full)
  python3 -I root-numbers/run.py --gp gp --sympow "${SYMPOW:-sympow}" --hmax 4000 --workers "${WORKERS:-10}" --check ;;
 --sympow) bash fibre-9-5/lvalue/sympow.sh | cmp - fibre-9-5/lvalue/sympow.txt ;;
 --lvalue)
  scratch=$(mktemp -d); trap 'rm -rf -- "$scratch"' EXIT
  python3 -I fibre-9-5/lvalue/replay.py check "${ERGODIS_BIN:?set ERGODIS_BIN to the Ergodis tools binary}" \
    "$scratch/sym5.cert" --cutoff 100000000 --bits 3 --threads 8 | cmp - fibre-9-5/lvalue/check.json ;;
 *) printf 'Usage: bash verification/replay.sh [--check|--graphs-full|--root-numbers-full|--sympow|--lvalue]\n' >&2; exit 2 ;;
esac
