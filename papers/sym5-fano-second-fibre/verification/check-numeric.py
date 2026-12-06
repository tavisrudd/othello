"""Fail-closed portable replay of the paper's numerical evidence."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys


HERE = Path(__file__).resolve().parent
EXPECTED_FILES = {
    "README.md",
    "analytic/coarse-derivative.cert",
    "analytic/coarse-replay.json",
    "analytic/coarse-summary.json",
    "analytic/central-value.cert",
    "analytic/check-direct.py",
    "analytic/check_native.txt",
    "analytic/direct.cert",
    "analytic/direct.json",
    "analytic/refine.py",
    "analytic/refined.json",
    "analytic/sym5.local",
    "analytic/tail.txt",
    "analytic/value_native.txt",
    "calibration/check.py",
    "calibration/checked.txt",
    "check-numeric.py",
    "criterion/check.py",
    "criterion/checked.txt",
    "criterion/targets.txt",
    "height-inputs.md",
    "heights/assemble.py",
    "heights/assembly.txt",
    "heights/diagonal.json",
    "heights/matrix.json",
    "heights/mixed.json",
    "heights/regulator.json",
    "periods/coarse-derivative.json",
    "periods/comparison.json",
    "periods/comparison.py",
    "replay.sh",
}


def require(condition, description):
    if not condition:
        raise ValueError(description)


def main():
    manifest = json.loads((HERE / "numeric-manifest.json").read_text())
    require(manifest["schema"] == 1, "unsupported numerical manifest")
    require(set(manifest["files"]) == EXPECTED_FILES, "numerical manifest surface differs")
    for name, record in manifest["files"].items():
        relative = Path(name)
        require(not relative.is_absolute() and ".." not in relative.parts,
                "manifest path escapes verification directory")
        path = HERE / relative
        require(not path.is_symlink() and path.resolve().is_relative_to(HERE),
                "manifest path is not paper-local")
        data = path.read_bytes()
        require(len(data) == record["bytes"] and
                hashlib.sha256(data).hexdigest() == record["sha256"],
                "artifact identity mismatch: " + name)
    checks = [
        ("analytic/check-direct.py", "analytic/direct.json"),
        ("analytic/refine.py", "analytic/refined.json"),
        ("heights/assemble.py", "heights/assembly.txt"),
        ("periods/comparison.py", "periods/comparison.json"),
        ("criterion/check.py", "criterion/checked.txt"),
        ("calibration/check.py", "calibration/checked.txt"),
    ]
    for script, expected in checks:
        require(script in manifest["files"] and expected in manifest["files"],
                "replay surface missing from manifest")
        path = HERE / script
        result = subprocess.check_output([sys.executable, "-I", "-B", str(path)],
                                         cwd=path.parent, timeout=120)
        require(result == (HERE / expected).read_bytes(),
                "regenerated output differs: " + expected)
    print("PASS: artifact hashes and sizes, dense endpoints and native receipts, "
          "moment refinement, height determinant, rational periods, complete bounded "
          "square-class search, target-band arithmetic and uncertified calibration.")


if __name__ == "__main__":
    main()
