#!/usr/bin/env bash
# Run from the repository root.
set -euo pipefail
dir=notes/C1370/t4-3
bin=${ERGODIS_TOOLS:-$HOME/.cache/ergodis/target/ergodis-private/release/ergodis-tools}
"$bin" symmetric-power-l ap --curve 0,1,0,8,-448 --primes <(printf '%s\n' 5 7 11) --verify | cmp - "$dir/ap.out"
python3 -I "$dir/arm-control.py" | cmp - "$dir/arm-control.json"
python3 -I "$dir/core-check.py" | cmp - "$dir/core-check.json"
bash notes/C1370/replay.sh t4-3
