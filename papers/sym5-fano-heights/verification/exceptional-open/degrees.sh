#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
# Portable replay uses the integer checker without loading a Rust library.
if [[ " $* " == *" --portable "* ]]; then
    python3 degrees.py . "$@"
else
    python3 degrees.py "${ERGODIS_RLIB:?set ERGODIS_RLIB to the compiled Ergodis library}" "$@"
fi
