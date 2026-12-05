#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
card=notes/C1341
for bundle in jacobian frobenius cartier smt content; do
    bash "$card/stage-b-$bundle/replay.sh"
done
for pair in 'check_chordal_secant secant' 'check_cusp_incidence cusp-incidence' 'check_stage_b_limits limits' 'stage-b-cusp-check cusp-output' 'check_branch_trace trace'; do
    read -r driver output <<< "$pair"
    uv run --with sympy==1.14.0 python "$card/$driver.py" | cmp - "$card/stage-b-$output.txt"
done
for bundle in local-models dyadic-check denominator-check betti; do bash "$card/stage-b-$bundle/replay.sh"; done
for manifest in "$card"/stage-b-*.sha256; do sha256sum --quiet -c "$manifest"; done
bash "$card/stage-b-periods/replay.sh"
for mode in mixed chen chen-control; do bash "$card/stage-b-periods/replay.sh" "$mode"; done
bash "$card/stage-b-diagonal-balls/replay.sh"
for bundle in rigid-cup degree anchor-bound anchor-separation cusp-anchor mixed-precision cm-control target-height; do
    bash "$card/stage-b-$bundle/replay.sh"
done
