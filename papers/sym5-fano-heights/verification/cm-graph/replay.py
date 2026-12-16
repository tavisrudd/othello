"""Portable arithmetic replay from the enumerated rows and certified input balls."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

base = Path(__file__).resolve().parent
lengths = {}
for line in (base / "BYTES").read_text().splitlines():
    size, name = line.split()
    lengths[name] = int(size)
for line in (base / "SHA256SUMS").read_text().splitlines():
    digest, name = line.split()
    data = (base / name).read_bytes()
    if sha256(data).hexdigest() != digest or (name != "BYTES" and lengths.pop(name) != len(data)):
        raise ValueError(name)
if lengths:
    raise ValueError("Files missing from SHA256SUMS")

for task in ("height-bound", "group-sum", "check"):
    out = subprocess.check_output([sys.executable, "-I", "-B", str(base / (task + ".py"))])
    if task == "check":
        print(out.decode(), end="")
    elif out != (base / (task + ".json")).read_bytes():
        raise ValueError(task + " certificate mismatch")
