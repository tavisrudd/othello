#!/usr/bin/env bash
# C1363: compute one marked graph sum file  measure/P-SOURCE-MARKING.json  (heavy at p = 401:
# about 10 min with 4 workers).  Usage: run-marking.sh P SOURCE SIGNED_MARKING WORKERS
# Needs SAGE (SageMath 10.9) and ENUMLINES (cc -std=c17 -O3 support/enumlines.c).
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
timeout "${MARKING_TIMEOUT:-15m}" "${SAGE:-sage}" -python measure/marked_sums.py "$1" "$2" "$3" \
    --binary "$ENUMLINES" --workers "$4"
