#!/usr/bin/env bash
# Replay of the finite group and capacity cross-checks in optimal_selmer_fields.tex.
# Checks SHA256SUMS, reruns verify_optimal.py in a temporary directory, and compares outputs byte for byte.
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
for c in python3 sha256sum cmp; do
  command -v "$c" >/dev/null || { echo "replay.sh: '$c' not on PATH" >&2; exit 1; }
done
sha256sum --quiet -c SHA256SUMS
tmp=$(mktemp -d); trap 'rm -rf -- "$tmp"' EXIT
cp verify_optimal.py "$tmp/"
(cd "$tmp" && python3 -I -B verify_optimal.py > /dev/null)
cmp "$tmp/results/minima_through_n6.csv" results/minima_through_n6.csv
cmp "$tmp/results/certificate.json" results/certificate.json
echo "replay: all outputs reproduced"
