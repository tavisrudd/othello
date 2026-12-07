#!/usr/bin/env bash
# Deterministic replay for the verification bundle.
# Run from any directory: bash verification/replay.sh (or make check from the paper root).
# Regenerates sym3_cofinite_checks.json into a temporary directory, compares it
# byte for byte with the tracked file, and verifies SHA256SUMS.
set -euo pipefail
B="$(cd "$(dirname "$0")" && pwd)"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
(cd "$B" && sha256sum -c SHA256SUMS)
uv run --python 3.12 --with sympy==1.13.3 python "$B/sym3_cofinite_checks.py" "$TMP/sym3_cofinite_checks.json"
cmp "$TMP/sym3_cofinite_checks.json" "$B/sym3_cofinite_checks.json"
echo "sym3-griffiths-cofinite replay: OK"
