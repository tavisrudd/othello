#!/usr/bin/env bash
# Run value, then independent trace check; print stable kernel receipts.
set -euo pipefail
case_dir=$(cd -- "$(dirname -- "$0")/${1:?case}" && pwd)
case "$1" in
  t6) curve=1,0,1,17,-37; cutoff=70000 ;;
  t4-3) curve=0,1,0,8,-448; cutoff=100000 ;;
  *) exit 2 ;;
esac
bin=${ERGODIS_TOOLS:-$HOME/.cache/ergodis/target/ergodis-private/release/ergodis-tools}
action=${2:---check}
case "$action" in --write|--check) ;; *) exit 2 ;; esac
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
ulimit -v 2800000
args=(--curve "$curve" --local "$case_dir/sym3.local" --cutoff "$cutoff"
      --twice-s 4 --derivative-order 2 --bits 6 --smoothing 1 --threads 8)
for step in value check; do
  verify=()
  if [[ $step == check ]]; then verify+=(--verify-traces); fi
  timeout 12m nice -n 10 "$bin" symmetric-power-l "$step" "${args[@]}" --certificate "$work/sym3.cert" "${verify[@]}" > "$work/$step.raw"
  sed -E -e '/^seconds /d' -e 's@^certificate=[^ ]+ @certificate=sym3.cert @' -e 's/ seconds=[0-9.]+$//' "$work/$step.raw" > "$work/$step.out"
done
for name in sym3.cert value.out check.out; do
  case "$action" in
    --write) cp "$work/$name" "$case_dir/$name" ;;
    --check) cmp "$work/$name" "$case_dir/$name" ;;
    *) exit 2 ;;
  esac
done
tail -n 4 "$work/check.out"
