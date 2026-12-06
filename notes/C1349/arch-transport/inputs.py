"""Materialize exactly the imported Green recurrences, proofs and finite coefficients."""

import hashlib
from pathlib import Path
import subprocess
import sys

REV = "85026e5ee13783cdcc2d06f8a0388b6d10166e21"
dest = Path(sys.argv[1])
for line in Path("source-SHA256SUMS").read_text().splitlines():
    expected, path = line.split(maxsplit=1)
    data = subprocess.check_output(["git", "cat-file", "blob", REV + ":" + path])
    assert hashlib.sha256(data).hexdigest() == expected, path
    if "/verification/green/" in path or path.endswith("/matrix.json"):
        (dest / Path(path).name).write_bytes(data)
