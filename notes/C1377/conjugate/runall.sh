#!/usr/bin/env bash
# Regenerate every output of the bundle into DIR (default: a temporary directory) in parallel.
# Needs Python 3 with NumPy and SymPy as $PY.  About 6 minutes wall on 12 cores, under 1 GiB each.
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
cd "$here"
export PYTHONDONTWRITEBYTECODE=1
PY=${PY:-python3}
dir=${1:?usage: runall.sh DIR}
mkdir -p "$dir/out"
$PY candidates.py > "$dir/candidates.json"
$PY sibling.py > "$dir/sibling.json"
$PY family.py > "$dir/family.json"
$PY la_odd.py > "$dir/la_odd.json" &
$PY smoothness.py > "$dir/smoothness.json" &
while read -r name args; do
  $PY conj.py $args > "$dir/out/$name.json" &
done < runs.txt
fail=0
for j in $(jobs -p); do wait "$j" || fail=1; done
exit $fail
