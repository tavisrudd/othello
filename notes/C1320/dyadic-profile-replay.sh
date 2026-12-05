#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
dir=notes/C1320
tmpdir=$(mktemp -d)
trap 'rm -rf -- "$tmpdir"' EXIT
sha256sum --check --status "$dir/dyadic-profile.sha256"
python3 - "$dir/dyadic-profile.sha256" <<'PY'
from pathlib import Path
import sys
for line in Path(sys.argv[1]).read_text().splitlines():
    if line.startswith('# ') and ' bytes  ' in line:
        count,name = line[2:].split(' bytes  ',1)
        if Path(name).stat().st_size != int(count):
            raise ValueError(f'size mismatch: {name}')
PY
# Runs native SMT then Evolve in the current worker, before the word search.
python3 "$dir/dyadic-profile-search.py" --check
python3 "$dir/dyadic-profile-search.py" --profile-check > "$tmpdir/scan"
cmp "$dir/dyadic-profile-scan.json" "$tmpdir/scan"
python3 "$dir/dyadic-profile-domains.py" "$dir/dyadic-profile-search.json.xz" > "$tmpdir/domains"
cmp "$dir/dyadic-profile-domains.json" "$tmpdir/domains"
python3 "$dir/dyadic-profile-verify.py" "$dir/dyadic-profile-search.json.xz" --native > "$tmpdir/verify"
cmp "$dir/dyadic-profile-verify.json" "$tmpdir/verify"
for stage in dilations cones chambers; do
    python3 "$dir/dyadic-profile-$stage.py" > "$tmpdir/$stage"
    cmp "$dir/dyadic-profile-$stage.json" "$tmpdir/$stage"
done
python3 "$dir/dyadic-profile-residual.py" --check > "$tmpdir/residual"
cmp "$dir/dyadic-profile-residual.json" "$tmpdir/residual"
python3 "$dir/dyadic-profile-verify.py" "$dir/dyadic-profile-residual.json.xz" --native > "$tmpdir/residual-verify"
cmp "$dir/dyadic-profile-residual-verify.json" "$tmpdir/residual-verify"
python3 "$dir/dyadic-profile-exchange.py" > "$tmpdir/exchange"
python3 - "$tmpdir/exchange" "$dir/dyadic-profile-exchange.json.xz" <<'PY'
import lzma
from pathlib import Path
import sys
if lzma.compress(Path(sys.argv[1]).read_bytes()) != Path(sys.argv[2]).read_bytes():
    raise ValueError('exchange receipt differs')
PY
echo 'PASS: exact domain, index minors, native rechecks, dilations, and exchange regions'
