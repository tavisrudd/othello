#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
base=$HOME/src
case "${1:-}" in --check|--generate) ;; *) echo "expected --check or --generate" >&2; exit 2;; esac
test "$(git -C "$base/ergodis" rev-parse HEAD)" = 80d88df0acfc1c7cdf00d32c707ef18b4d72895a
test "$(git -C "$base/ergodis-private" rev-parse HEAD)" = 7bbc1b16d00bc5d9284235797adc0fbd04427041
mkdir -p /tmp/persistent/tavis/c1722
tmp=$(mktemp -d /tmp/persistent/tavis/c1722/interior.XXXXXX)
mkdir -p "$tmp/src"
export CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-/tmp/persistent/tavis/c1722/interior-target}"
cp interior.rs "$tmp/src/main.rs"
cat > "$tmp/Cargo.toml" <<EOF
[package]
name="interior-prime"
version="0.1.0"
edition="2021"
[dependencies]
ergodis-modular={path="$base/ergodis/crates/modular"}
ergodis-symmetric-power-l={path="$base/ergodis-private/crates/symmetric-power-l"}
EOF
if test "${1:-}" = --check; then
    sha256sum -c SHA256SUMS
    cp interior.lock "$tmp/Cargo.lock"
else
    (cd "$tmp" && cargo generate-lockfile --offline)
    cp "$tmp/Cargo.lock" interior.lock
fi
(cd "$tmp" && cargo run --locked --release --offline -j2 --quiet) > "$tmp/interior.csv"
if test "${1:-}" = --check; then
    cmp "$tmp/interior.csv" interior.csv
else
    cp "$tmp/interior.csv" interior.csv
    sha256sum interior.rs interior.lock replay.sh interior.csv > SHA256SUMS
fi
