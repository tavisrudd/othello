#!/usr/bin/env bash
# From Othello: nix develop ~/src/ergodis/nix -c bash notes/C1339/stage4-picard/replay.sh --check
set -euo pipefail
cd "$(dirname "$0")"
lib=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"}
root="$HOME/.cache/ergodis/target/othello-c1339"
mkdir -p "$root"
work=$(mktemp -d "$root/picard.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
rustc --edition=2024 -O -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib" check.rs -o "$work/check"
case ${1:---check} in
    --generate) "$work/check";;
    --check) sha256sum --quiet --strict -c SHA256SUMS
             "$work/check" > "$work/certificate"
             cmp "$work/certificate" certificate.txt
             cat "$work/certificate";;
    *) exit 2;;
esac
