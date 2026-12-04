#!/usr/bin/env bash
# From the Othello root: nix develop ~/src/ergodis/nix -c bash notes/C1339/stage4d-recognition/replay.sh
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --strict --quiet --check SHA256SUMS
export PYTHONDONTWRITEBYTECODE=1
target="$HOME/.cache/ergodis/target/othello-c1339"
mkdir -p "$target"
work=$(mktemp -d "$target/recognition-replay.XXXXXXXX")
trap 'rm -r -- "$work"' EXIT
bash native.sh > "$work/counts.txt"
cmp counts.txt "$work/counts.txt"
python3 recognize.py --controls > "$work/controls.txt"
cmp controls.txt "$work/controls.txt"
python3 budget.py > "$work/budget.txt"
cmp budget.txt "$work/budget.txt"
python3 period.py > "$work/period.txt"
cmp period.txt "$work/period.txt"
printf '%s\n' 'Native counts, recognition controls, coverage and cost bounds, and period enclosures reproduced.'
