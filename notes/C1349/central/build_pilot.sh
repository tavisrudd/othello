#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"

: "${PILOT_ARCHIVE:?Supply the pinned source archive path}"
: "${PILOT_BUILD_DIR:?Supply a new absolute build path}"
: "${ERGODIS_RLIB:?Supply a prebuilt Rust 1.95 Ergodis rlib}"
: "${GP:?Supply the absolute path to GP}"
: "${RUSTC:=rustc}"
printf '%s  %s\n' d82580006db93a8c2f05862bc3e6e2b5e8248557b1f51ee3535e26ee426ec7e1 \
    "$PILOT_ARCHIVE" | sha256sum -c
mkdir -- "$PILOT_BUILD_DIR"
tar -xf "$PILOT_ARCHIVE" -C "$PILOT_BUILD_DIR"
"$RUSTC" --edition 2024 -C lto=thin -O --crate-type staticlib trace_library.rs \
    --extern "ergodis=$ERGODIS_RLIB" -L "dependency=$(dirname -- "$ERGODIS_RLIB")" \
    -o "$PILOT_BUILD_DIR/libtrace_library.a"
source_dir="$PILOT_BUILD_DIR/sympow-2.023.7"
python3 patch_stream.py "$source_dir"
cd -- "$source_dir"
sed -i 's/HELP2MAN=`which .*help2man`/HELP2MAN=\/bin\/true/' Configure
PATH="$(dirname -- "$GP"):$PATH" bash Configure
make -j2 sympow CFLAGS=-std=gnu17 LDFLAGS='../libtrace_library.a -lpthread -ldl -lm'
