#!/usr/bin/env bash
# From Othello: nix develop ~/src/ergodis/nix -c bash notes/C1339/stage4-weights/full-control.sh
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet --strict -c full.sha256
root="$HOME/.cache/ergodis/target/othello-c1339"
mkdir -p "$root"
scratch=$(mktemp -d "$root/control.XXXXXXXX")
trap 'rm -rf -- "$scratch"' EXIT
lib=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"}
# Preserve the pilot's input reader, individual determinants and period scanner.
{
    sed '/^    let mut calls = 0u64;/,$d' anchor_cost.rs
    printf '%s\n' '    verify_representative(&w)' '}'
    sed -n '/^fn main() {/,$p' anchor_cost.rs
    sed '/^\/\/!/d' full-control.rs
} > "$scratch/control.rs"
rustc --edition=2024 -A unused-imports -O -C panic=abort -C debuginfo=1 -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib" "$scratch/control.rs" -o "$scratch/control"
awk -f squares.awk certificate.txt > "$scratch/squares"
xz -dc full-anchors.txt.xz > "$scratch/table"
PYTHONDONTWRITEBYTECODE=1 python3 - "$scratch" <<'PY'
import sys
from pathlib import Path
from full_check import GROUP, load_table, orbit, squares, w_stabilizer
work = Path(sys.argv[1])
H = w_stabilizer(squares(work / "squares")["W"])
rows = load_table(work / "table")["WW"]
seen = set()
jobs = []
for action in GROUP:
    if action in seen: continue
    members = orbit(action, "WW", H)
    assert seen.isdisjoint(members)
    seen.update(members)
    p, mask = action
    degrees, index, anchor = rows[action]
    filename = work / ("row-%03d" % len(jobs))
    filename.write_text(" ".join(map(str, ["".join(map(str,p)), mask, *degrees, *anchor[1:]])))
    jobs.append(str(filename))
assert len(jobs) == 62 and seen == set(GROUP)
(work / "jobs").write_text("\n".join(jobs)+"\n")
PY
workers=${C1339_WORKERS:-12}
[[ "$workers" =~ ^([1-9]|1[0-2])$ ]]
bash idle-launch.sh xargs -P "$workers" -n 1 -a "$scratch/jobs" bash -c '"$0" "$2" < "$1"' "$scratch/control" "$scratch/squares"
echo 'WW: all 31 anchor values independently reproduced on 62 orbits covering all 3840 signed permutations'
