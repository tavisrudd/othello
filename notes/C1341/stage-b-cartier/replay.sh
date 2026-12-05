#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
scratch=$(mktemp -d)
trap 'rm -r -- "$scratch"' EXIT
lib=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"}
rustc --edition=2024 -C panic=abort -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib" quotient.rs -o "$scratch/quotient"
python3 search.py "$scratch/quotient" "${FPLLL:-fplll}" > "$scratch/result"
if [[ "${1:-}" == --record ]]; then
  cp "$scratch/result" certificate.json
else
  sha256sum --quiet --strict -c SHA256SUMS
  cmp "$scratch/result" certificate.json
fi
python3 check_independent.py
