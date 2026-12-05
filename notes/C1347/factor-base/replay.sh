#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
: "${GP:=gp}"
sha256sum --strict --quiet -c SHA256SUMS
"$GP" -fq -s 256M norms.gp | cmp - norms.txt
uv run --no-project --with python-flint==0.9.0 python generation.py | cmp - margin.txt
echo '807 generating ideals: norm census and strict generation inequality match'
