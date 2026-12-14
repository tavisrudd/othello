#!/usr/bin/env bash
# Run from the Othello repository root. Emit the certificate only on success.
set -euo pipefail
revision=a7410686b181cbf5a26902fcacd3b7d35401ea75
src=papers/sym5-fano-selmer/verification
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
git archive "$revision" "$src" | tar -xf - -C "$tmp"
cd "$tmp/$src"
export PYTHONDONTWRITEBYTECODE=1
nix shell nixpkgs#pari nixpkgs#sage -c bash <<'REPLAY'
set -euo pipefail
sha256sum --check --quiet SHA256SUMS
for name in reciprocal_pair frobenius-intersection; do
    sage -python "$name.py" | cmp - "$name.json"
done
gp -fq graph-two-traces-71.gp < /dev/null | cmp - graph-two-traces-71.out
sage -python admissibility_29.py | cmp - admissibility_29.json
sage -python - <<'PY'
from runpy import run_path
from sage.all import GF
pencil = run_path("elliptic-factor.py")
cubic, _ = pencil["cubic_identity"]()
field = GF(71)
for marking in (29, 42):
    pencil["check_smooth"](cubic, field, field(6) / (field(marking) - 1))
PY
sage -python recount-two-traces-71.py | cmp - recount-two-traces-71.json
for m in 29 42; do
    sage -python selmer_29_incidence.py "$m" | cmp - "selmer_29_incidence_$m.json"
done
for name in selmer_29 central_derivative cm_transfer; do
    sage -python "$name.py" | cmp - "$name.json"
done
sha256sum --check --quiet SHA256SUMS
sage -python - <<'PY'
from pathlib import Path
import hashlib, json
from sage.all import pari
from sage.version import version
files = sorted(line.split("  ",1)[1] for line in Path("SHA256SUMS").read_text().splitlines())
assert len(files) == len(set(files)) == 112
assert version == '10.9' and tuple(map(int, pari("version()"))) == (2, 17, 3)
outputs = ["graph-two-traces-71.out"] + [f"{x}.json" for x in (
    "reciprocal_pair", "frobenius-intersection", "admissibility_29", "recount-two-traces-71",
    "selmer_29_incidence_29", "selmer_29_incidence_42", "selmer_29", "central_derivative", "cm_transfer")]
assert set(outputs) <= set(files)
print(json.dumps(dict(
    versions={"sage":version, "pari":"2.17.3"},
    manifest_sha256=hashlib.sha256(Path("SHA256SUMS").read_bytes()).hexdigest(),
    manifest_bytes=Path("SHA256SUMS").stat().st_size,
    file_bytes={name:Path(name).stat().st_size for name in files},
    smooth_markings_mod_71=[29,42], matches=sorted(outputs)),
    sort_keys=True, indent=2))
PY
REPLAY
