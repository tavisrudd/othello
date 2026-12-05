"""Verify retained inputs and replay the period and rational comparison."""
import hashlib
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent

for line in (HERE / "SHA256SUMS").read_text().splitlines():
    digest, name = line.split("  ", 1)
    assert hashlib.sha256((HERE / name).read_bytes()).hexdigest() == digest, name

subprocess.run([sys.executable, "period/replay.py"], cwd=HERE, check=True)
subprocess.run([sys.executable, "check.py", "."], cwd=HERE, check=True)
actual = subprocess.check_output(
    [sys.executable, "compare.py", "primary.json", "control.json"], cwd=HERE
)
assert actual == (HERE / "comparison.json").read_bytes(), "comparison changed"
print("Certified period and rational comparison replayed exactly.")
