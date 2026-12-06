#!/usr/bin/env bash
# Generate one dense certificate or replay it and prove every good-prime trace.
set -euo pipefail
mode=${1:?supply value or check}
out=${2:?supply the absolute path of the certificate}
here=$(cd -- "$(dirname -- "$0")" && pwd)
bin=${ERGODIS_TOOLS:-ergodis-tools}
args=(--curve 0,0,0,-3024,-26136 --local "$here/sym5.local"
      --cutoff 14600000000 --twice-s 6 --smoothing 1 --bits 3
      --threads 8 --derivative-order 2 --certificate "$out")
case "$mode" in
    value) exec "$bin" symmetric-power-l value "${args[@]}" ;;
    check) exec "$bin" symmetric-power-l check "${args[@]}" --verify-traces ;;
    *) echo "expected value or check" >&2; exit 2 ;;
esac
