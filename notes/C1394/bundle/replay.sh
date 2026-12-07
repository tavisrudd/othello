#!/usr/bin/env bash
# C1394 replay. Run from any directory: bash replay.sh (or bash notes/C1394/bundle/replay.sh)
# Regenerates the JSON in a temporary directory, compares it byte for byte
# with the tracked file, and checks SHA256SUMS.
set -euo pipefail
B="$(cd "$(dirname "$0")" && pwd)"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
(cd "$B" && sha256sum -c SHA256SUMS)
uv run --python 3.12 --with sympy==1.13.3 python "$B/c1394_checks.py" "$TMP/c1394_checks.json"
cmp "$TMP/c1394_checks.json" "$B/c1394_checks.json"
echo "C1394 replay: OK"
