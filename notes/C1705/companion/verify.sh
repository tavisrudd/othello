#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c SHA256SUMS
tmp=$(mktemp -d "${TMPDIR:-/tmp}/c1705-XXXXXXXX")
bash compute.sh "$tmp"
for f in local.out 5.bin 5.value 5.replay m165.value m165.replay; do
    cmp "$f" "$tmp/$f"
done
echo "Both companion computations reproduced."
