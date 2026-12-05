#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../../.."
sha256sum -c notes/C1341/stage-b-rigid-cup/SHA256SUMS
scratch_result=$(mktemp)
trap 'rm -f "$scratch_result"' EXIT
uv run --with python-flint==0.9.0 python notes/C1341/stage-b-rigid-cup/check.py --precision 90 --output "$scratch_result"
cmp "$scratch_result" notes/C1341/stage-b-rigid-cup/certificate.json
printf '%s\n' 'Exact 11-adic residues and 25-digit overlap agree.'
