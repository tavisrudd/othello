#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
case "${1:---check}" in
  --check|--stdout) mode="${1:---check}" ;;
  *) printf '%s\n' 'usage: bash replay.sh [--check|--stdout]' >&2; exit 2 ;;
esac
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT

run_gp() (
  ulimit -v 3920000
  SYMP5_BITS="$1" LC_ALL=C timeout -k 5s 300s "${GP:-gp}" -f -q \
    -s 352M -D parisizemax=3G sym5-leading-term.gp </dev/null
)

for bits in 128 176; do
  if ! run_gp "$bits" >"$scratch/$bits.out" 2>"$scratch/$bits.err" ||
      [[ $(tail -n 1 "$scratch/$bits.out") != ok ]]; then
    cat "$scratch/$bits.err" >&2
    exit 1
  fi
  sed -n '/^precision_check=/p' "$scratch/$bits.out" >"$scratch/$bits.agree"
  test -s "$scratch/$bits.agree"
done
diff -u "$scratch/128.agree" "$scratch/176.agree" >&2
cat "$scratch/128.out" "$scratch/176.out" >"$scratch/replay.stdout"

if [[ $mode == --stdout ]]; then
  cat "$scratch/replay.stdout"
else
  sha256sum -c SHA256SUMS
  diff -u replay.stdout "$scratch/replay.stdout"
fi
