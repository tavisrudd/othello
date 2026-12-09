#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
MODE="fast"
if [[ "${1:-}" == "--detector-c" ]]; then
  MODE="detector-c"
elif [[ "${1:-}" == "--detector-rust" ]]; then
  MODE="detector-rust"
fi

(cd "$ROOT/verification" && sha256sum -c SHA256SUMS --quiet)

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
cp -r "$ROOT/verification" "$TMP/verification"

(
  cd "$TMP/verification/detector43"
  python3 verify_tensor.py > /dev/null
  python3 verify_local.py > /dev/null
  python3 verify_raw.py > /dev/null
  python3 verify_specialization_43.py > /dev/null
)
(
  cd "$TMP/verification/arithmetic"
  python3 certify_walks.py > /dev/null
  python3 verify_norms.py > /dev/null
  python3 rank_bounds.py > /dev/null
  python3 verify_returns.py > /dev/null
  python3 verify_selmer.py > /dev/null
)

diff -ru "$ROOT/verification/detector43/results" "$TMP/verification/detector43/results"
diff -u "$ROOT/verification/detector43/specialization_43.json" "$TMP/verification/detector43/specialization_43.json"
diff -ru "$ROOT/verification/arithmetic/results" "$TMP/verification/arithmetic/results"
echo "replay: all fast certificates reproduced byte-for-byte"

if [[ "$MODE" == "detector-c" ]]; then
  (
    cd "$TMP/verification/detector43"
    python3 run_detector_43.py
  )
  python3 - "$ROOT/verification/detector43/detector_43_results.json" "$TMP/verification/detector43/detector_43_results.json" << 'PY'
import json, sys
a = json.load(open(sys.argv[1]))
b = json.load(open(sys.argv[2]))
for m in ("+s", "-s"):
    assert a["markings"][m]["raw_row"] == b["markings"][m]["raw_row"]
    assert a["markings"][m]["functional_r2_14r3_3r4_10r5_mod17"] == b["markings"][m]["functional_r2_14r3_3r4_10r5_mod17"]
    for rep in ("h2", "h5", "h5p", "h3"):
        assert a["markings"][m]["reps"][rep]["lines"] == b["markings"][m]["reps"][rep]["lines"]
        assert a["markings"][m]["reps"][rep]["sigma"] == b["markings"][m]["reps"][rep]["sigma"]
print("replay --detector-c: all p=43 line counts and sigma points reproduced exactly")
PY
elif [[ "$MODE" == "detector-rust" ]]; then
  rustc -O "$TMP/verification/detector43/fano_verify_rs.rs" -o "$TMP/fano_verify_rs"
  python3 - "$ROOT/verification/detector43/detector_43_results.json" "$TMP/verification/detector43/setup_case.py" "$TMP/fano_verify_rs" << 'PY'
import json, subprocess, sys, tempfile
from pathlib import Path
ref = json.load(open(sys.argv[1]))
setup_py, rs_bin = sys.argv[2], sys.argv[3]
with tempfile.TemporaryDirectory() as td:
    for rep in ("h2", "h5", "h5p", "h3"):
        cfg = Path(td) / f"cfg_{rep}.txt"
        subprocess.run(["python3", setup_py, "--p", "43", "--d0", "2", "--nonres", "8", "--s0", "0", "--s1", "1", "--rep", rep, "--out", str(cfg)], check=True, stdout=subprocess.DEVNULL)
        out = json.loads(subprocess.check_output([rs_bin, str(cfg), "12"]).decode())
        exp = ref["markings"]["+s"]["reps"][rep]
        assert out["lines"] == exp["lines"] and out["sigma"] == exp["sigma"]
print("replay --detector-rust: all p=43 line counts and sigma points reproduced independently")
PY
fi
