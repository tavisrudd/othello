#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"

sha256sum -c SHA256SUMS
replay_dir=$(mktemp -d)
trap 'rm -rf -- "$replay_dir"' EXIT

export C1339_BASIS_OUTPUT="$replay_dir/basis"
"${PARI_GP:-gp}" -fq -s 256M local_kummer.gp > "$replay_dir/output" 2> "$replay_dir/stderr"
if [[ -s "$replay_dir/stderr" ]]; then
    cat "$replay_dir/stderr" >&2
    exit 1
fi
diff -u certificate.txt "$replay_dir/output"
printf '%s  %s\n' 15cceba9fe6fd001e69c54d9215583569f272b425e44ce505853a3f27fbdc3fd "$C1339_BASIS_OUTPUT" | sha256sum --check --status
