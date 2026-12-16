#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if (( $# > 1 )) || [[ $# == 1 && $1 != --geometry && $1 != --full ]]; then
    echo 'Usage: bash check.sh [--geometry|--full]' >&2
    exit 2
fi
python3 -I -B check.py
if (( $# )); then
    python3 -I -B preflight.py --check
    python3 -I -B transport.py --pari | cmp - transport.json
    echo 'Geometry, tensor and PARI transport agree.'
    if [[ $1 == --full ]]; then
        bash reproduce.sh
        echo 'All four rows reproduced.'
    fi
fi
