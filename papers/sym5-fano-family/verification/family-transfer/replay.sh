#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --strict --quiet -c SHA256SUMS
python3 check.py | cmp - certificate.txt
