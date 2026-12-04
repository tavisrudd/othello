#!/usr/bin/env bash
# Independent scalar recount. Invoke inside the compiler shell described in the guide.
set -euo pipefail
cd "$(dirname "$0")"
(cd .. && sha256sum --quiet --strict -c SHA256SUMS)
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
awk -f squares.awk marked-incidences.txt > "$scratch/squares"
xz -dc ../data/full-anchors.txt.xz > "$scratch/table"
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
if [[ ${1:---sample} == --sample ]]; then
    # This is the same signed permutation as the worked crossing in the text.
    awk '$1=="g" && $2=="WW" && $3=="42013" && $4==28 {
        printf "%s %s", $3, $4
        for (i=6;i<=10;i++) printf " %s", $i
        for (i=12;i<=NF;i++) printf " %s", $i
        print ""
    }' "$scratch/table" > "$scratch/example"
    "$scratch/control" "$scratch/example" < "$scratch/squares"
    echo 'All 31 support values for the worked WW row reproduced.'
    exit
fi
[[ $1 == --all ]]
workers=${HEIGHT_WORKERS:-1}
[[ "$workers" =~ ^([1-9]|1[0-2])$ ]]
choom -n 1000 -- xargs -P "$workers" -n 1 -a "$scratch/jobs" bash -c '"$0" "$2" < "$1"' "$scratch/control" "$scratch/squares"
echo 'WW: all 31 anchor values independently reproduced on 62 orbits covering all 3840 signed permutations'
