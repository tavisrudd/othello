#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
bin=${ERGODIS_TOOLS:-"$HOME/.cache/ergodis/target/ergodis-private/release/ergodis-tools"}
exec "$bin" symmetric-power-l tail --curve 0,0,0,26136,20555964 --local sym5.local \
    --cutoff 300000000000 --derivative-order 2 --cutoffs \
    200000000000 300000000000 400000000000 450000000000 500000000000 \
    550000000000 600000000000 650000000000 700000000000 750000000000 \
    800000000000 850000000000 900000000000 950000000000 1000000000000 1050000000000 1100000000000 1150000000000
