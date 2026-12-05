#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
dir=notes/C1320
work=$(mktemp -d)
checker_pid=
cleanup() {
    if [[ -n "$checker_pid" ]]; then
        kill "$checker_pid" 2>/dev/null || true
        wait "$checker_pid" 2>/dev/null || true
    fi
    rm -rf -- "$work"
}
trap cleanup EXIT
sha256sum --check --status "$dir/depth-profile.sha256"
python3 - "$dir/depth-profile.sha256" <<'PY'
from pathlib import Path
import sys
for line in Path(sys.argv[1]).read_text().splitlines():
    if line.startswith('# ') and ' bytes  ' in line:
        size,name=line[2:].split(' bytes  ',1)
        if Path(name).stat().st_size!=int(size):
            raise ValueError(f'byte count mismatch: {name}')
PY
receipt() {
    local name=$1
    shift
    "$@" > "$work/$name"
    cmp "$dir/depth-profile-$name.json" "$work/$name"
}
python3 "$dir/dyadic-profile-native.py" --check
receipt native python3 "$dir/depth-profile-native.py"
receipt four-hull python3 "$dir/depth-profile-four-hull.py"
# Independent integer-frame enumeration and the other exact certificates
# use separate processes and do not write to the checkout.
python3 "$dir/depth-profile-four-hull.py" --independent > "$work/four-hull-check" &
checker_pid=$!
for name in five quartets backbone; do
    receipt "$name" python3 "$dir/depth-profile-$name.py" --check
    receipt "$name-verify" python3 "$dir/dyadic-profile-verify.py" "$dir/depth-profile-$name.json.xz" --native
done
for name in edge octet six-fork symbolic ray; do
    receipt "$name" python3 "$dir/depth-profile-$name.py"
done
wait "$checker_pid"
checker_pid=
cmp "$dir/depth-profile-four-hull-check.json" "$work/four-hull-check"
echo 'PASS: dyadic depth, four-leaf ranks, six-site frontier, and proper-product lifts'
