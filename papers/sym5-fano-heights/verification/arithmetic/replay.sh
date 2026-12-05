#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet --strict -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT

python3 saturation.py --portable > "$work/saturation.txt"
gp -fq twist.gp >> "$work/saturation.txt"
diff -u saturation.txt "$work/saturation.txt"
python3 tate-minors.py | diff -u tate-minors.txt -
python3 torsion.py | diff -u torsion.json -
python3 dyadic.py --portable | diff -u dyadic.txt -

if [[ -n ${ERGODIS_RLIB:-} ]]; then
    rustc --edition=2024 -C panic=abort -L "dependency=$(dirname "$ERGODIS_RLIB")" \
        --extern "ergodis=$ERGODIS_RLIB" rank.rs -o "$work/rank"
    python3 saturation.py "$work/rank" | diff -u - <(python3 saturation.py --portable)
    python3 torsion.py --native-rank-driver "$work/rank" | diff -u torsion.json -
    python3 dyadic.py "$work/rank" | diff -u dyadic.txt -
fi
printf '%s\n' 'Saturation, Tate minors, torsion and dyadic certificate checks passed.'
