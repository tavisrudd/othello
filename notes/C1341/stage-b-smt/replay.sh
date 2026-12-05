#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../../.."
sha256sum -c notes/C1341/stage-b-smt/SHA256SUMS
python3 notes/C1341/stage-b-smt/check.py "${1:-$HOME/.cache/ergodis/target/ergodis-private/debug/ergodis}"
