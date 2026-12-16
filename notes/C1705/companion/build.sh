#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")"; pwd)
tmp=$(cd "$1"; pwd)
src=$HOME/src/ergodis-private/crates
mkdir -p "$tmp/twist/src"
cp "$src/ball-setup/src/evaluate.rs" "$tmp/twist/src/"
cp "$here/m165.rs" "$tmp/twist/src/main.rs"
cp "$here/m165.local" "$tmp/twist/src/"
cat > "$tmp/twist/Cargo.toml" <<TOML
[package]
name = "m165"
version = "0.1.0"
edition = "2021"
[dependencies]
ergodis-ball-setup = {path="$src/ball-setup",features=["flint"]}
ergodis-symmetric-power-l = {path="$src/symmetric-power-l"}
TOML
cd "$tmp/twist"
cp "$here/m165.lock" Cargo.lock
cargo build --locked --offline --release -j4
RAYON_NUM_THREADS=6 target/release/m165 330000000 > "$tmp/m165.value"
