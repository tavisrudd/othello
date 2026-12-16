#!/usr/bin/env bash
# Portable bounded verification; no external checkout or native evaluator.
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
python3 -I -B "$here/check-numeric.py"
python3 -I -B "$here/graph/check.py"
python3 -I -B "$here/companion/check.py"
