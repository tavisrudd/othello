"""Verify the relative shared source inputs pinned for this certificate."""

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for row in json.loads((ROOT / "source-manifest.json").read_text()):
    payload = (ROOT / row["path"]).read_bytes()
    assert len(payload) == row["bytes"]
    assert hashlib.sha256(payload).hexdigest() == row["sha256"], row["path"]
print("Shared root formulas, Gauss model and incidence source hashes match.")
