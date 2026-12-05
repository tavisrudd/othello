"""Write or verify canonical SHA-256 and byte-count manifests in this bundle."""

import hashlib
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
mode = sys.argv[1] if len(sys.argv) > 1 else "--check"
assert mode in ("--check", "--write")
files = sorted(
    p
    for p in root.rglob("*")
    if p.is_file()
    and not any(
        part.startswith(".") or part == "__pycache__"
        for part in p.relative_to(root).parts
    )
    and p not in (root / "SHA256SUMS", root / "sizes.txt")
)
sizes = "".join(f"{p.stat().st_size} {p.relative_to(root).as_posix()}\n" for p in files)
if mode == "--write":
    (root / "sizes.txt").write_text(sizes)
else:
    assert (root / "sizes.txt").read_text() == sizes, "Byte-count manifest differs"
files = sorted(files + [root / "sizes.txt"])
hashes = "".join(
    f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(root).as_posix()}\n"
    for p in files
)
if mode == "--write":
    (root / "SHA256SUMS").write_text(hashes)
else:
    assert (root / "SHA256SUMS").read_text() == hashes, "SHA-256 manifest differs"
print("Manifests written." if mode == "--write" else "SHA-256 and byte counts match.")
