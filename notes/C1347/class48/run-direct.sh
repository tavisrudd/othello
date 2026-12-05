#!/usr/bin/env bash
# A single low-priority relation collection; obtain the host's heavy slot first.
set -euo pipefail
cd "$(dirname "$0")"
: "${GP:=gp}"
log=${1:?pass the path of a new log file}
(set -o noclobber; : > "$log")
(
    ulimit -v 1400000
    exec timeout --kill-after=10s 90m choom -n 1000 -- nice -n 15 "$GP" -fq -s 160M direct.gp
) >>"$log" 2>&1
grep -E '^CLASS_NUMBER [1-9][0-9]*$' "$log"
grep -E '^INVARIANTS \[' "$log"
grep -E '^SEVEN_VALUATIONS \[' "$log"
