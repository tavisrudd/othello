#!/usr/bin/env bash
# Run from the repository root. Each step has its own cap.
set -euo pipefail
dir=notes/C1370/t2
bin=${ERGODIS_TOOLS:-$HOME/.cache/ergodis/target/ergodis-private/release/ergodis-tools}
action=${1:---check}
case "$action" in --write|--check) ;; *) exit 2 ;; esac
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
ulimit -v 2300000
args=(--curve 1,1,0,416,-9617 --local "$dir/sym3.local" --cutoff 900000 --twice-s 4 --derivative-order 2 --bits 6 --smoothing 1 --threads 8)
"$bin" symmetric-power-l tail "${args[@]}" --cutoffs 900000 | cmp - "$dir/tail.out"
"$bin" symmetric-power-l ap --curve 1,1,0,416,-9617 --verify --primes <(printf '%s\n' 5 11 13) | cmp - "$dir/ap.out"
for step in value check; do
    extra=()
    if [[ $step == check ]]; then extra+=(--verify-traces); fi
    timeout 14m nice -n 10 "$bin" symmetric-power-l "$step" "${args[@]}" --certificate "$work/sym3.cert" "${extra[@]}" > "$work/$step.raw"
    sed -E -e '/^seconds /d' -e 's@^certificate=[^ ]+ @certificate=sym3.cert @' -e 's/ seconds=[0-9.]+$//' "$work/$step.raw" > "$work/$step.out"
done
for f in sym3.cert value.out check.out; do
    if [[ $action == --write ]]; then cp "$work/$f" "$dir/$f"; else cmp "$work/$f" "$dir/$f"; fi
done
tail -n 1 "$work/check.out"
