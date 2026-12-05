#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../../.."
dir=notes/C1341/stage-b-mixed-precision
sha256sum --strict --quiet -c "$dir/SHA256SUMS"
export PYTHONDONTWRITEBYTECODE=1
uv run --no-project --with python-flint==0.9.0 --with mpmath==1.3.0 python "$dir/precision.py" | cmp - "$dir/certificate.txt"
