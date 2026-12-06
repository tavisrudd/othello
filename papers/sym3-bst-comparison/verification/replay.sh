#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
cd "$here"
sha256sum --quiet --strict -c COMPUTATIONAL-SHA256SUMS
export PYTHONDONTWRITEBYTECODE=1
case "${1:---check}" in
  --check)
    python3 -B stage2f/portable.py
    (cd stage2e && python3 -B check.py)
    python3 -B stage2d/lvalue/check-certificate.py >/dev/null
    ;;
  --profile)
    tmp=$(mktemp)
    trap 'rm -f -- "$tmp"' EXIT
    (cd stage2e && python3 -B profile.py) > "$tmp"
    cmp stage2e/profile.json "$tmp"
    ;;
  --comparison)
    tmp=$(mktemp -d)
    trap 'rm -rf -- "$tmp"' EXIT
    for name in orders comparison; do
      (cd stage2f && uv run -q --with python-flint==0.9.0 --with sympy==1.14.0 python -B "$name.py") > "$tmp/$name.json"
      cmp "stage2f/$name.json" "$tmp/$name.json"
    done
    ;;
  --singular)
    tmp=$(mktemp -d)
    trap 'rm -rf -- "$tmp"' EXIT
    for item in 'diagonal diagonal' 'diagonal diagonal-control --control' 'mixed_cusp mixed-cusp' 'mixed_cusp mixed-control --control'; do
      read -r program output arg <<< "$item"
      uv run -q --with python-flint==0.9.0 --with sympy==1.14.0 python -B "stage2f/$program.py" ${arg:+"$arg"} > "$tmp/$output.json"
      cmp "stage2f/$output.json" "$tmp/$output.json"
    done
    ;;
  --source|--regular)
    tmp=$(mktemp -d)
    trap 'rm -rf -- "$tmp"' EXIT
    if [[ "$1" == --source ]]; then
      items=('stage2a exact_checks' 'stage2a branch_contraction' 'stage2a kernel_certificate' 'stage2b lattice_bound')
    else
      items=('stage2d/transport transport' 'stage2d/transport mixed')
    fi
    for item in "${items[@]}"; do
      read -r dir name <<< "$item"
      (cd "$dir" && uv run -q --with python-flint==0.9.0 --with sympy==1.14.0 python -B "$name.py") > "$tmp/$name.out"
      cmp "$dir/$name.out" "$tmp/$name.out"
    done
    ;;
  --native-lvalue)
    : "${ERGODIS_TOOLS:?Set ERGODIS_TOOLS to the pinned executable}"
    printf '%s  %s\n' 9f88ee9025baebee1a5285a005ede7abf4c4860658e8715c6e306e66f83148dd "$ERGODIS_TOOLS" | sha256sum --quiet -c
    (cd stage2d/lvalue && "$ERGODIS_TOOLS" symmetric-power-l check --curve 1,1,0,1,0 --local sym3.local --cutoff 100000 --twice-s 4 --derivative-order 2 --smoothing 1 --bits 6 --threads 8 --certificate sym3.cert --verify-traces)
    ;;
  --pari)
    (cd stage2d/lvalue && gp -q lvalue.gp </dev/null) | diff - stage2d/lvalue/lvalue.out
    ;;
  *) echo "Usage: $0 [--check|--profile|--comparison|--singular|--source|--regular|--native-lvalue|--pari]" >&2; exit 2 ;;
esac
printf 'PASS %s\n' "${1:---check}"
