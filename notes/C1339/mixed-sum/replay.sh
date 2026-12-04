#!/usr/bin/env bash
set -euo pipefail
bundle=notes/C1339/mixed-sum
cd -- "$(git -C "$(dirname -- "$0")" rev-parse --show-toplevel)"
library=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis-private/debug/deps/libergodis-9c2c036edc8169f1.rlib"}
sha256sum --check --quiet "$bundle/SHA256SUMS"
python3 "$bundle/tangent-replay.py" --check
bash "$bundle/line-algebra-replay.sh" --check "$library"
bash "$bundle/control-replay.sh" --check "$library"
bash "$bundle/deformation-replay.sh" --check "$library"
for script in base-replay.py chart-circuit.py implicit_equation.py; do
    uv run --offline --with sympy==1.14.0 python "$bundle/$script" --check
done
uv run --offline --with sympy==1.14.0 python "$bundle/chart-circuit.py" --control --check
python3 "$bundle/witness.py" --check
printf '%s\n' 'Stage 3b circuits, witnesses, degree checks and determinant controls pass.'
