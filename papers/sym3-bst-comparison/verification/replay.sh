#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
cd "$here"
sha256sum --quiet --strict -c COMPUTATIONAL-SHA256SUMS
export PYTHONDONTWRITEBYTECODE=1
case "${1:---check}" in
  --check)
    python3 -B cusps/portable.py
    (cd walls && python3 -B check.py)
    python3 -B data/lvalue/check-certificate.py >/dev/null
    ;;
  --profile)
    tmp=$(mktemp)
    trap 'rm -f -- "$tmp"' EXIT
    (cd walls && python3 -B profile.py) > "$tmp"
    cmp walls/profile.json "$tmp"
    ;;
  --comparison)
    tmp=$(mktemp -d)
    trap 'rm -rf -- "$tmp"' EXIT
    for name in orders comparison; do
      (cd cusps && uv run -q --with python-flint==0.9.0 --with sympy==1.14.0 python -B "$name.py") > "$tmp/$name.json"
      cmp "cusps/$name.json" "$tmp/$name.json"
    done
    ;;
  --singular)
    tmp=$(mktemp -d)
    trap 'rm -rf -- "$tmp"' EXIT
    for item in 'diagonal diagonal' 'diagonal diagonal-control --control' 'mixed_cusp mixed-cusp' 'mixed_cusp mixed-control --control'; do
      read -r program output arg <<< "$item"
      uv run -q --with python-flint==0.9.0 --with sympy==1.14.0 python -B "cusps/$program.py" ${arg:+"$arg"} > "$tmp/$output.json"
      cmp "cusps/$output.json" "$tmp/$output.json"
    done
    ;;
  --source|--regular)
    tmp=$(mktemp -d)
    trap 'rm -rf -- "$tmp"' EXIT
    if [[ "$1" == --source ]]; then
      items=('source exact_checks' 'source branch_contraction' 'source kernel_certificate' 'lattice lattice_bound')
    else
      items=('data/transport transport' 'data/transport mixed')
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
    (cd data/lvalue && "$ERGODIS_TOOLS" symmetric-power-l check --curve 1,1,0,1,0 --local sym3.local --cutoff 100000 --twice-s 4 --derivative-order 2 --smoothing 1 --bits 6 --threads 8 --certificate sym3.cert --verify-traces)
    ;;
  --pari)
    (cd data/lvalue && gp -q lvalue.gp </dev/null) | diff - data/lvalue/lvalue.out
    ;;
  *) echo "Usage: $0 [--check|--profile|--comparison|--singular|--source|--regular|--native-lvalue|--pari]" >&2; exit 2 ;;
esac
printf 'PASS %s\n' "${1:---check}"
