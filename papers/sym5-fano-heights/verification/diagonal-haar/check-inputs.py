"""Verify the shared paper sources against their relative-path manifest."""

import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
sources = json.loads((root / "source-manifest.json").read_text())
for row in sources:
    path = root / row["source_relative_to_bundle"]
    payload = path.read_bytes()
    assert len(payload) == row["bytes"], f"Source byte-count drift: {path.name}"
    assert (
        hashlib.sha256(payload).hexdigest() == row["sha256"]
    ), f"Source hash drift: {path.name}"
print("Shared printed gauge, source and cup inputs match their pinned hashes.")
