#!/usr/bin/env bash
# C1377 depth-1 bundle replay.  From the repository root:
#   bash notes/C1377/depth1/replay.sh
# Always: hashes, scan.py, covers.py (standard-library Python, a few seconds).
# Optional routes, skipped with a notice when the tool is not provided:
#   GP=/path/to/gp          sibling_cover.gp (PARI/GP 2.17)
#   SAGE=/path/to/sage      marked sums at 53 and the numbers N_s (SageMath 10.9; about 3 minutes)
# e.g.  GP=$(nix shell nixpkgs#pari -c which gp) SAGE=$(nix shell nixpkgs#sage -c which sage) bash ...
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
root=$(cd "$here/../../.." && pwd)
export PYTHONDONTWRITEBYTECODE=1
cd "$here"
sha256sum --quiet -c SHA256SUMS
(cd "$root" && sha256sum --quiet -c "$here/INPUTS.sha256")
python3 scan.py | cmp - scan.json
python3 covers.py | cmp - covers.json
if [[ -n "${GP:-}" ]]; then
    "$GP" -q sibling_cover.gp < /dev/null 2>&1 | cmp - sibling_cover.out
else
    echo "GP not set: sibling_cover.out not regenerated"
fi
if [[ -n "${SAGE:-}" ]]; then
    S="$root/papers/sym5-fano-selmer/verification"
    D="$root/papers/sym5-griffiths-density/verification/detector-23"
    work=$(mktemp -d)
    trap 'rm -rf -- "$work"' EXIT
    # control: the wrapper reproduces the published row at 23, and N_3 = N_-3 = 5
    "$SAGE" -python marked.py "$S" 23 9 3 | cmp - "$S/marked-sums-k1/23-w-3.json"
    "$SAGE" -python compute_n.py "$D" "$S/marked-sums-k1/23-w-3.json" "$S/marked-sums-k1/23-w--3.json" \
        | grep -c '"N": 5' | cmp - <(echo 2)
    for a in "52 23 30" "15 11 42" "16 4 49" "29 20 33"; do
        set -- $a
        for s in $2 $3; do
            "$SAGE" -python marked.py "$S" 53 "$1" "$s" | cmp - "marked-sums/53-$1-$s.json"
        done
        "$SAGE" -python compute_n.py "$D" "marked-sums/53-$1-$2.json" "marked-sums/53-$1-$3.json" \
            | cmp - "n-53-$1.json"
    done
else
    echo "SAGE not set: marked sums and N_s not regenerated"
fi
echo "C1377 depth-1 bundle replayed"
