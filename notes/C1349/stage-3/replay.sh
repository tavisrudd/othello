#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
sha256sum --strict -c SHA256SUMS
python3 -B check.py | diff -u expected.txt -
