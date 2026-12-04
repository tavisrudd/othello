#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
export LC_ALL=C
if [[ $(pkg-config --modversion flint) != 3.6.0 ]]; then
    printf '%s\n' 'FLINT 3.6.0 is required.' >&2
    exit 1
fi
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
flint_flags=$(pkg-config --cflags --libs flint)
read -r -a flint_flags <<< "$flint_flags"
flint_libdir=$(pkg-config --variable=libdir flint)
"${CC:-cc}" -std=c11 -O2 -Wall -Wextra -Werror -fPIC -shared theta.c "${flint_flags[@]}" \
    -Wl,-rpath,"$flint_libdir" -o "$tmp/theta.so"
uv run --with sympy==1.14.0 --with numpy==2.5.5 --with scipy==1.17.1 \
    python control.py "$tmp/theta.so" "$@" > "$tmp/output.json"
case ${1:-} in
    --check) cmp "$tmp/output.json" output.json ;;
    --generate) cp -- "$tmp/output.json" output.json ;;
    *) cat "$tmp/output.json" ;;
esac
