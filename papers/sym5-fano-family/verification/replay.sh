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
  ;;
 --graphs-full) bash family-graphs/replay.sh all ;;
 *) printf 'Usage: bash verification/replay.sh [--check|--graphs-full]\n' >&2; exit 2 ;;
esac
