#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
export LC_ALL=C
[[ $(pkg-config --modversion flint) == 3.6.0 ]]
tmp=$(mktemp -d)
trap 'rm -- "$tmp/characteristic.so"; rmdir -- "$tmp"' EXIT
flags=$(pkg-config --cflags --libs flint)
read -r -a flags <<< "$flags"
flint_libdir=$(pkg-config --variable=libdir flint)
cc -std=c11 -O2 -Wall -Wextra -Werror -fPIC -shared characteristic.c "${flags[@]}" \
    -Wl,-rpath,"$flint_libdir" -o "$tmp/characteristic.so"
uv run --with sympy==1.14.0 --with numpy==2.5.5 \
    python characteristic.py "$tmp/characteristic.so"
