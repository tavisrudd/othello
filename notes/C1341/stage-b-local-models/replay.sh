#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet --strict -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -r -- "$work"' EXIT
extract() {
    awk -v tag="#+begin_src $1" '$0 == tag {printing=1; next} $0 == "#+end_src" {printing=0} printing' "$2"
}
for prime in three seven; do
    extract singular "../stage-b-content-$prime.org" > "$work/model.sing"
    Singular -q < "$work/model.sing" | awk 'index($0,"// ** redefining ") != 1' > "$work/$prime.out"
    cmp "$prime.txt" "$work/$prime.out"
done
extract python ../stage-b-content-seven.org > "$work/discriminant.py"
uv run --with sympy==1.14.0 python "$work/discriminant.py"
