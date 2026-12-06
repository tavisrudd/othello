#!/usr/bin/env bash
# Measure the four marking classes sequentially by prime; allow four class workers per marking.
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
root=$(git -C "$here" rev-parse --show-toplevel)
if [[ ${1:-} != --guard ]]; then
    [[ $# == 1 ]] || { echo 'usage: measure.sh FRESH_OUTPUT_DIRECTORY' >&2; exit 2; }
    destination=$(realpath -m -- "$1")
    mkdir -- "$destination"
    exec systemd-run --user --scope --quiet --unit="c1368-graphs-$$" -p MemoryMax=4G \
        -p MemorySwapMax=0 -p MemoryAccounting=yes nice -n 10 choom -n 1000 -- \
        bash "$here/measure.sh" --guard "$destination"
fi
out=$2
cg="/sys/fs/cgroup$(awk -F: '$1=="0"{print $3}' /proc/self/cgroup)"
[[ $(cat "$cg/memory.max") == 4294967296 && $(cat "$cg/memory.swap.max") == 0 ]]
[[ $(ps -o ni= -p $$ | xargs) == 10 && $(cat /proc/self/oom_score_adj) == 1000 ]]
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
"${CC:-cc}" -std=c17 -O3 "$root/papers/sym5-fano-family/verification/fibre-9-5/graphs/support/enumlines.c" -o "$tmp/enumlines"
for job in '359 z 125' '359 z -125' '359 w 152' '359 w -152' '349 z 35' '349 z -35' '349 w 79' '349 w -79'; do
    read -r p source s <<< "$job"
    label="$p-$source-$s"
    printf '%s start %s\n' "$(date -Is)" "$label" >> "$out/resource.log"
    # Keep each Sage process group in the shared cap. Stop the group on a cap event.
    setsid timeout -k 10s 200m "${SAGE:-sage}" -python "$root/notes/C1368/screen/graphs.py" marking "$p" "$source" "$s" \
        --binary "$tmp/enumlines" --workers 4 > "$out/$label.part" 2> "$out/$label.log" &
    pid=$!
    while kill -0 "$pid" 2>/dev/null; do
        if awk '$1=="max" && $2>0 {hit=1} END {exit !hit}' "$cg/memory.events"; then
            kill -TERM -- "-$pid" 2>/dev/null || true
            sleep 1
            kill -KILL -- "-$pid" 2>/dev/null || true
            echo 'Aggregate memory cap reached' >&2
            exit 81
        fi
        sleep 3
    done
    status=0
    wait "$pid" || status=$?
    printf '%s end %s rc=%s peak_bytes=%s\n' "$(date -Is)" "$label" "$status" "$(cat "$cg/memory.peak")" >> "$out/resource.log"
    (( status == 0 )) || exit "$status"
    awk '$1=="max" && $2!=0 {exit 1}' "$cg/memory.events"
    mv -- "$out/$label.part" "$out/$label.json"
done
