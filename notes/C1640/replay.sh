#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export BIN=${BIN:-$HOME/.cache/ergodis/target/ergodis-private/release/deps/ergodis_tools-ea85a802467d449a}
printf '%s  %s\n' 9f88ee9025baebee1a5285a005ede7abf4c4860658e8715c6e306e66f83148dd "$BIN" | sha256sum --quiet -c -
sha256sum --quiet -c SHA256SUMS
sha256sum --quiet -c jet.sha256
case "${1:---all}" in
 --hash-only) exit 0;;
 --all) bash run.sh --check; bash derivatives.sh --check;;
 *) exit 2;;
esac
