#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../../.."
sha256sum -c notes/C1341/stage-b-cm-control/SHA256SUMS
scratch_dir=$(mktemp -d)
trap 'rm -r "$scratch_dir"' EXIT
export PYTHONDONTWRITEBYTECODE=1
uv run --with python-flint==0.9.0 --with mpmath==1.3.0 python notes/C1341/stage-b-cm-control/check.py > "$scratch_dir/output"
cmp "$scratch_dir/output" notes/C1341/stage-b-cm-control/output.txt
uv run --with python-flint==0.9.0 --with mpmath==1.3.0 python notes/C1341/stage-b-cm-control/check.py --digits 130 --order 100 --steps 80 > "$scratch_dir/control"
cmp "$scratch_dir/control" notes/C1341/stage-b-cm-control/control.txt
uv run --with python-flint==0.9.0 --with mpmath==1.3.0 python notes/C1341/stage-b-cm-control/mesh.py > "$scratch_dir/mesh"
cmp "$scratch_dir/mesh" notes/C1341/stage-b-cm-control/mesh-output.txt
uv run --with python-flint==0.9.0 --with mpmath==1.3.0 python notes/C1341/stage-b-cm-control/mesh.py --digits 130 --order 100 --steps 80 > "$scratch_dir/mesh-control"
cmp "$scratch_dir/mesh-control" notes/C1341/stage-b-cm-control/mesh-control.txt
printf '%s\n' 'CM midpoint paths and mixed mesh reproduced.'
