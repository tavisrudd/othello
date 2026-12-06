#!/usr/bin/env bash
set -euo pipefail
mode=${1:?expected value, check or tail}
bin=${ERGODIS_TOOLS:-ergodis-tools}
here=$(cd "$(dirname "$0")" && pwd)
request=(--curve 0,0,0,-3024,-26136 --local "$here/sym5.local" --cutoff 20000000000
         --twice-s 6 --smoothing 1 --smoothing 1.25 --threads 8)
case "$mode" in
    value)
        work=$(mktemp -d)
        trap 'rm -rf -- "$work"' EXIT
        "$bin" symmetric-power-l value "${request[@]}" --certificate "$work/central-value.cert"
        cmp -- "$work/central-value.cert" "$here/central-value.cert"
        ;;
    check)
        "$bin" symmetric-power-l check "${request[@]}" --certificate "$here/central-value.cert" --verify-traces
        ;;
    tail)
        "$bin" symmetric-power-l tail "${request[@]}" --cutoffs 20000000000 | cmp - "$here/tail.txt"
        cat "$here/tail.txt"
        ;;
    *) echo 'Expected value, check or tail.' >&2; exit 2 ;;
esac
