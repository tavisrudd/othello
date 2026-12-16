#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if (( $# > 1 )); then exit 2; fi
python3 -I -B replay.py
case "${1:---check}" in
    --check) ;;
    --sage) bash sage-replay.sh ;;
    --transport)
        uv run --with python-flint==0.9.0 --with mpmath==1.3.0 python -B transport.py | cmp - transport.json
        echo 'Transport verified'
        ;;
    *) exit 2 ;;
esac
