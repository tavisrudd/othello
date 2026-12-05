#!/usr/bin/env bash
set -euo pipefail
set +m
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"

mode=${1:?Supply prefix or full}
run_directory=${2:?Supply a new log directory}
unset PILOT_SMALL_ONLY PILOT_HIGH_START PILOT_PRIME_START PILOT_PRIME_STOP
case "$mode" in
    prefix)
        export PILOT_PREFIX=10000000 PILOT_TIMEOUT=90s
        boundaries=(0 3343333 7111111 10000001)
        expected_large_primes=664132
        ;;
    full)
        export PILOT_PREFIX=1890058240 PILOT_TIMEOUT=6h
        boundaries=(0 500000000 780000000 1005000000 1228000000 1450000000 1672000000 1890058241)
        expected_large_primes=93077791
        ;;
    *) exit 2 ;;
esac
export PILOT_VM_KIB=180000
mkdir -- "$run_directory"

pids=()
cleanup() {
    local active=()
    mapfile -t active < <(jobs -pr)
    if (( ${#active[@]} > 0 )); then
        local pid
        for pid in "${active[@]}"; do
            kill -TERM -- "-$pid" 2>/dev/null || true
        done
        for pid in "${active[@]}"; do
            wait "$pid" 2>/dev/null || true
        done
    fi
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

PILOT_SMALL_ONLY=1 setsid bash time_range.sh "$run_directory/small" &
pids+=("$!")
for (( index=0; index+1<${#boundaries[@]}; index++ )); do
    PILOT_PRIME_START=${boundaries[index]} PILOT_PRIME_STOP=${boundaries[index+1]} \
        setsid bash time_range.sh "$run_directory/shard-$index" &
    pids+=("$!")
done

failed=0
for pid in "${pids[@]}"; do
    if ! wait "$pid"; then
        failed=1
    fi
done
if (( failed )); then
    echo "One or more shards failed. All worker groups have been reaped." >&2
    exit 1
fi
python3 merge_shards.py "$run_directory" "$expected_large_primes" "$PILOT_PREFIX" "${boundaries[@]}"
