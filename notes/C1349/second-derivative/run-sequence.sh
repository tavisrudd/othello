#!/usr/bin/env bash
# Serial guarded production, with durable completion owned inside the scope.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
self=$here/$(basename -- "$0")
cap=1073741824
limit=18000

atomic_text() {
    python3 - "$1" "$2" <<'PY'
import os, pathlib, sys, tempfile
path = pathlib.Path(sys.argv[1])
fd, temporary = tempfile.mkstemp(prefix='.'+path.name+'.', dir=path.parent)
try:
    with os.fdopen(fd, 'w') as out:
        out.write(sys.argv[2]+'\n')
        out.flush()
        os.fsync(out.fileno())
    os.replace(temporary, path)
    directory = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)
finally:
    if os.path.exists(temporary):
        os.unlink(temporary)
PY
}

publish() {
    python3 - "$1" "$2" <<'PY'
import os, pathlib, sys
source, target = map(pathlib.Path, sys.argv[1:])
with source.open('rb') as inp:
    os.fsync(inp.fileno())
os.replace(source, target)
directory = os.open(target.parent, os.O_RDONLY | os.O_DIRECTORY)
try:
    os.fsync(directory)
finally:
    os.close(directory)
PY
}

verify_stats() {
    python3 - "$run" "$cap" "$limit" <<'PY'
import pathlib, sys
root, cap, limit = pathlib.Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
for stage in ('value', 'check'):
    tokens = (root/(stage+'.stats')).read_text().split()
    pairs = [token.split('=', 1) for token in tokens]
    if any(len(pair) != 2 for pair in pairs):
        raise SystemExit('malformed '+stage+' stats')
    values = dict(pairs)
    expected = {'exit', 'elapsed_seconds', 'peak_bytes', 'cap_bytes', 'memory_events'}
    if len(pairs) != len(values) or values.keys() != expected:
        raise SystemExit('unexpected '+stage+' stats fields')
    values = {key: int(value) for key, value in values.items()}
    if not (values['exit'] == 0 and 0 <= values['elapsed_seconds'] <= limit
            and 0 <= values['peak_bytes'] <= cap and values['cap_bytes'] == cap
            and values['memory_events'] == 0):
        raise SystemExit('resource or exit failure in '+stage+' stats')
PY
}

finish_locked() {
    verify_stats
    local temporary=$run/.direct-check.$$.json
    if ! python3 "$here/check-direct.py" --certificate "$run/derivative.cert" \
        --value "$run/value.stdout" --check "$run/check.stdout" \
        --local "$here/sym5.local" > "$temporary"; then
        rm -f -- "$temporary"
        return 1
    fi
    publish "$temporary" "$run/direct-check.json"
    atomic_text "$run/state" complete
}

resource_step() {
    stage=$1
    atomic_text "$run/state" "running $stage"
    local start=$SECONDS code peak events elapsed
    set +e
    timeout --signal=TERM --kill-after=5s "$limit" \
        nice -n 10 choom -n 1000 -- bash "$here/production.sh" \
        "$stage" "$run/derivative.cert" > "$run/$stage.stdout" 2> "$run/$stage.stderr"
    code=$?
    set -e
    peak=$(cat "$cgroup/memory.peak")
    events=$(awk '$1=="max" || $1=="oom" || $1=="oom_kill" {s+=$2} END {print s+0}' \
        "$cgroup/memory.events")
    elapsed=$((SECONDS-start))
    atomic_text "$run/$stage.stats" \
        "exit=$code elapsed_seconds=$elapsed peak_bytes=$peak cap_bytes=$cap memory_events=$events"
    if (( code != 0 )); then return "$code"; fi
    if (( peak > cap || events != 0 )); then return 83; fi
    if (( elapsed > limit )); then return 124; fi
}

usage() {
    echo 'usage: run-sequence.sh --run NEW_DIR | --reconcile EXISTING_DIR' >&2
    exit 2
}

(( $# == 2 )) || usage
mode=$1
case "$mode" in --run|--reconcile|--guard) ;; *) usage ;; esac
run=$(realpath -m -- "$2")

if [[ $mode == --run ]]; then
    # mkdir is the admission gate: an existing directory is never reused.
    mkdir -- "$run"
    atomic_text "$run/state" prepared
    export RAYON_NUM_THREADS=8
    # The worker, not this systemd-run client, owns all completion transitions.
    if systemd-run --user --scope --quiet --unit="c1349-derivatives-$$" \
        -p "MemoryMax=$cap" -p MemorySwapMax=0 -p MemoryAccounting=yes \
        bash "$self" --guard "$run"; then
        exit 0
    else
        code=$?
        # A failed client can coexist with a healthy or completed worker.
        # Only an unowned, never-started run may receive a launcher failure.
        exec 9> "$run/owner.lock"
        if flock -n 9; then
            if [[ $(cat "$run/state") == prepared ]]; then
                atomic_text "$run/state" "stopped launch exit=$code"
            fi
        fi
        exit "$code"
    fi
fi

[[ -d $run ]] || { echo 'run directory does not exist' >&2; exit 2; }
exec 9> "$run/owner.lock"
flock -n 9 || { echo 'run is owned by an active worker or reconciler' >&2; exit 75; }
if [[ $mode == --reconcile ]]; then
    # Incomplete or failed evidence leaves the existing state untouched.
    finish_locked
    exit 0
fi

[[ $(cat "$run/state") == prepared ]] || { echo 'guard requires a new prepared run' >&2; exit 2; }
stage=prepare
failed() {
    local code=$?
    trap - EXIT
    if (( code != 0 )); then
        atomic_text "$run/state" "stopped $stage exit=$code"
    fi
    exit "$code"
}
trap failed EXIT
trap 'exit 143' TERM
trap 'exit 130' INT
group=$(awk -F: '$1=="0" {print $3}' /proc/self/cgroup)
[[ -n $group ]] || { echo 'unified cgroup unavailable' >&2; exit 81; }
cgroup=/sys/fs/cgroup$group
[[ $(cat "$cgroup/memory.max") == "$cap" ]] || exit 81
[[ $(cat "$cgroup/memory.swap.max") == 0 ]] || exit 82
resource_step value
resource_step check
stage=verify
finish_locked
