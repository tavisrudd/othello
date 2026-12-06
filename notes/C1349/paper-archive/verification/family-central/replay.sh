#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --strict --quiet -c SHA256SUMS
python3 merge_shards.py "$PWD" 93077791 1890058240 \
    0 500000000 780000000 1005000000 1228000000 1450000000 \
    1672000000 1890058241 | cmp - merged.txt
python3 -B check-certificate.py | cmp - enclosure.txt
cat enclosure.txt
