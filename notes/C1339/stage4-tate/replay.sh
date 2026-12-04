#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lib=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"}
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT
rustc --edition=2024 -O -C panic=abort -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib" mean.rs -o "$build/mean"
if [[ ${1:-} == --run ]]; then "$build/mean"; exit; fi
case ${1:---check} in
  --generate) python3 independent.py "$build/mean" ;;
  --check) sha256sum --quiet --strict -c SHA256SUMS
           python3 independent.py "$build/mean" >"$build/certificate"
           cmp "$build/certificate" certificate.txt ;;
  *) exit 2 ;;
esac
