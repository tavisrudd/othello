#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
: "${PILOT_BINARY:=./sympow-2.023.7/sympow}"
: "${PILOT_CACHE:=$PWD/run-cache/sympow}"
: "${PILOT_TIME:=/nix/store/3xrn42w74kwf5il7qgs7fmpqz3380zq1-time-1.10/bin/time}"
: "${PILOT_TIMEOUT:=90s}"
label=${1:?Supply a log basename}
export SYMPOW_CACHEDIR="$PILOT_CACHE"
ulimit -v "${PILOT_VM_KIB:-1900000}"
"$PILOT_TIME" -f 'TIME wall_s=%e user_s=%U peak_kib=%M status=%x' -o "$label.time" \
  timeout --foreground -k 3s "$PILOT_TIMEOUT" choom -n 1000 -- nice -n 10 "$PILOT_BINARY" -verbose \
  -curve '[0,0,0,-3024,-26136]' -maxtable 1000000 -sp 5w1p8D0 >"$label.log" 2>&1
