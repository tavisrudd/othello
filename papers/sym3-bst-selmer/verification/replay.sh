#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

sha256sum -c SHA256SUMS

run_gp() {
  if command -v gp >/dev/null 2>&1; then
    gp -fq "$@"
  else
    nix shell nixpkgs#pari --command gp -fq "$@"
  fi
}

echo "--- Unconditional unit-witness and local-hypothesis verifier (no bnfinit, no ERH) ---"
run_gp -s 512M verify_bst.gp

echo "--- Unconditional mod-5 Frobenius-graph cycle independence detector ---"
run_gp detect_bst.gp

echo "--- ERH class-group replay (PARI bnfinit with Bach GRH bound c2=12) ---"
run_gp -s 1G erh_class.gp
