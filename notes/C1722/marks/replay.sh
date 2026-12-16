#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
base=$HOME/src
case "${1:-}" in --check|--generate) ;; *) echo "expected --check or --generate" >&2; exit 2;; esac
test "$(git -C "$base/ergodis" rev-parse HEAD)" = 80d88df0acfc1c7cdf00d32c707ef18b4d72895a
test "$(git -C "$base/ergodis-private" rev-parse HEAD)" = 7bbc1b16d00bc5d9284235797adc0fbd04427041
mkdir -p /tmp/persistent/tavis/c1722
tmp=$(mktemp -d /tmp/persistent/tavis/c1722/marks.XXXXXX)
mkdir -p "$tmp/src"
export CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-/tmp/persistent/tavis/c1722/marks-target}"
cp marks.rs "$tmp/src/main.rs"
cat > "$tmp/Cargo.toml" <<EOF
[package]
name="marks-prime"
version="0.1.0"
edition="2021"
[dependencies]
ergodis-modular={path="$base/ergodis/crates/modular"}
ergodis-symmetric-power-l={path="$base/ergodis-private/crates/symmetric-power-l"}
EOF
if test "${1:-}" = --check; then
    sha256sum -c SHA256SUMS
    cp marks.lock "$tmp/Cargo.lock"
else
    (cd "$tmp" && cargo generate-lockfile --offline)
    cp "$tmp/Cargo.lock" marks.lock
fi
(cd "$tmp" && cargo run --locked --release --offline -j2 --quiet) > "$tmp/marks.csv"
if test "${1:-}" = --check; then
    cmp "$tmp/marks.csv" marks.csv
else
    cp "$tmp/marks.csv" marks.csv
    sha256sum marks.rs marks.lock replay.sh marks.csv > SHA256SUMS
fi
