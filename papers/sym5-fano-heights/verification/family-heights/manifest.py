"""Validate package bytes and existing public mathematical dependencies."""

from pathlib import Path
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
if sys.argv[1:] != ["--check"]:
    raise SystemExit("Use --check")
for filename in ["manifest.json", "dependencies.json"]:
    for relative, record in json.loads((HERE / filename).read_text()).items():
        path = HERE / relative
        data = path.read_bytes()
        assert (
            len(data) == record["bytes"]
            and hashlib.sha256(data).hexdigest() == record["sha256"]
        ), relative
for line in (HERE / "SHA256SUMS").read_text().splitlines():
    digest, relative = line.split(maxsplit=1)
    assert (
        hashlib.sha256((HERE / relative).read_bytes()).hexdigest() == digest
    ), relative
