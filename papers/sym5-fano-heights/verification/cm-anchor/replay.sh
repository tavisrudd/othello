#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
: "${GP:=gp}"
if (($# > 1)) || (($# == 1)) && [[ $1 != --numerics ]]; then
  echo 'usage: bash replay.sh [--numerics]' >&2
  exit 2
fi
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
names=(curve sympower-signs smooth)
if (($# == 1)); then names+=(hecke); fi
for name in "${names[@]}"; do
    (ulimit -v 2000000; timeout 600s "$GP" -fq -s 512M "$name.gp" < /dev/null) > "$work/$name.txt"
    diff -u "$name.txt" "$work/$name.txt"
    printf '%s\n' "$name: identical"
done
sha256sum -c SHA256SUMS
