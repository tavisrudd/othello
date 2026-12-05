#!/usr/bin/env bash
# From the repository root: bash notes/C1345/replay.sh
set -euo pipefail
cd "$(dirname "$0")"
export PARI_PREFIX=${PARI_PREFIX:-/nix/store/3zjg4rmw71l431zv6s4z5jpvlikqjg5h-pari-2.17.3}
export PKG_CONFIG_PATH=${FLINT_PKG_CONFIG_PATH:-/nix/store/163bhc7ifqvqmyc6l7fgn540xv8yz53l-flint-3.6.0/lib/pkgconfig:/nix/store/wjfai7nny77igkc51xj1izpz2gz6j366-gmp-with-cxx-6.3.0-dev/lib/pkgconfig:/nix/store/3x84h5a14zhnr2gvk0vmbp5671dixky8-mpfr-4.2.2-dev/lib/pkgconfig}${PKG_CONFIG_PATH:+:$PKG_CONFIG_PATH}
sha256sum -c SHA256SUMS
nix develop "${ERGODIS_NIX:-$HOME/src/ergodis/nix}" -c bash local/replay.sh
"$PARI_PREFIX/bin/gp" -f -q -s 100000000 local/prime-control.gp </dev/null | diff -u local/prime-control.txt -
bash analytic/replay.sh --check
python3 period/replay.py
python3 compare.py analytic/primary.json analytic/control.json | diff -u comparison.json -
echo 'Verified analytic, period, and conditional comparison certificates.'
