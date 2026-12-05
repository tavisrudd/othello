#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet --strict -c SHA256SUMS
output=$(mktemp)
trap 'rm -f -- "$output"' EXIT
uv run --with sympy==1.14.0 python check.py > "$output"
cmp certificate.txt "$output"
cat "$output"
