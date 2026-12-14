#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/../../.."
paths=(notes/C1555/graph/{manifest.sh,measure.py,run.sh,transport.py,rows.json,transport.json}
 notes/C1349/graphs/transport/verify.py
 notes/C1331/k1-native/{adapter,trace,pair_trace}.py
 notes/C1322/computational-audit/fixed-lines/enumlines.c
 papers/sym5-fano-selmer/verification/{elliptic-factor,fixed_lines,twist_fixed_lines,k1_lines,k1_fixed_class,source_orbits,conjugate_pair}.py)
for path in "${paths[@]}"; do
 sha256sum "$path"
 wc -c "$path"
done
