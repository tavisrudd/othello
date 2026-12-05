#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../../.."
sha256sum -c notes/C1341/stage-b-cusp-anchor/SHA256SUMS
scratch_result=$(mktemp)
trap 'rm -f "$scratch_result"' EXIT
PYTHONDONTWRITEBYTECODE=1 uv run --with python-flint==0.9.0 --with mpmath==1.3.0 python notes/C1341/stage-b-cusp-anchor/direct_ball.py --digits 240 --order 260 --target 1e-125 > "$scratch_result"
cmp "$scratch_result" notes/C1341/stage-b-cusp-anchor/direct-ball-certificate.txt
printf '%s\n' 'Direct cusp enclosure reproduced.'
