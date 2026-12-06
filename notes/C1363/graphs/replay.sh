#!/usr/bin/env bash
# C1363 graph replay at u = 9/5 (adapted from papers/sym5-fano-family/verification/family-graphs).
#   check            manifest, geometry certificate, transport control, rows (seconds)
#   domains P        regenerate lines-P.json (P = 149: 30 s; P = 401: minutes)
#   marking P S M W  regenerate measure/P-S-M.json with W workers and compare
#                    (149: about 5 min with 1 worker; 401: heavy, see report.org)
# Tools: GP, SINGULAR, SAGE, CC (defaults: gp, Singular, sage, cc on PATH).
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python=${PYTHON:-python3}; sage=${SAGE:-sage}; gp=${GP:-gp}; singular=${SINGULAR:-Singular}

case "${1:-check}" in
    check)
        sha256sum --strict --quiet -c SHA256SUMS
        "$python" geometry/check.py --gp "$gp" --singular "$singular" --check
        GP="$gp" "$python" transport/control.py | cmp - transport/control.json
        "$python" assemble.py | cmp - rows.json
        ;;
    domains)
        timeout 15m "$sage" -python check-lines.py "$2" | cmp - "lines-$2.json"
        ;;
    marking)
        scratch=$(mktemp -d); trap 'rm -rf -- "$scratch"' EXIT
        "${CC:-cc}" -std=c17 -O3 support/enumlines.c -o "$scratch/enumlines"
        SAGE="$sage" ENUMLINES="$scratch/enumlines" bash measure/run-marking.sh "$2" "$3" "$4" "${5:-1}" \
            | cmp - "measure/$2-$3-$4.json"
        ;;
    *) printf 'Usage: %s [check|domains P|marking P SOURCE SIGNED_MARKING [WORKERS]]\n' "$0" >&2; exit 2 ;;
esac
