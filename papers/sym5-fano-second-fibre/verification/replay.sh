#!/usr/bin/env bash
# Portable bounded verification; no external checkout or native evaluator.
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
exec python3 -I -B "$here/check-numeric.py"
