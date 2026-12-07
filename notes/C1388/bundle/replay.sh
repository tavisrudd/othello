#!/usr/bin/env bash
# Replay the C1388 exact checks and compare with the committed certificate.
# Usage (from any directory): bash notes/C1388/bundle/replay.sh
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
uv run --quiet --no-project --with sympy==1.13.3 python3 -I "$here/ceresa_s4.py" > "$tmp/ceresa_s4.json"
cmp "$tmp/ceresa_s4.json" "$here/ceresa_s4.json"
(cd "$here" && sha256sum -c SHA256SUMS)
echo "C1388 replay: OK"
