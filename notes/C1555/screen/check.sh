#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
R=${ERGODIS_RLIB:-$HOME/.cache/ergodis/target/ergodis-private/release/deps/libergodis-c0b20d7c58c59330.rlib}
work=$(mktemp -d)
trap 'rm -f "$work/trace" "$work/traces" "$work/rows.tsv"; rmdir "$work"' EXIT
rustc --edition 2024 -C lto=thin -C panic=abort -O trace.rs --extern ergodis="$R" -L dependency="$(dirname "$R")" -o "$work/trace"
"$work/trace" > "$work/traces"
python3 filter.py "$work/traces" > "$work/rows.tsv"
case "${1:-check}" in
    generate) cp "$work/rows.tsv" rows.tsv ;;
    check) cmp "$work/rows.tsv" rows.tsv; sha256sum -c SHA256SUMS ;;
    *) exit 2 ;;
esac
