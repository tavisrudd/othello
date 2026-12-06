"""Replay one bounded computation from a verified snapshot."""

import argparse
from pathlib import Path
import subprocess
import sys
import tempfile

if not __debug__:
    raise RuntimeError("The Green solver requires Python assertions. Unset PYTHONOPTIMIZE.")

args = argparse.ArgumentParser()
args.add_argument("piece", choices=("diagonal", "mixed", "assemble", "check"))
args.add_argument("--record", action="store_true", help="record a newly generated certificate")
options = args.parse_args()
with tempfile.TemporaryDirectory(prefix=".green-", dir=Path.cwd()) as directory:
    source = Path(directory)
    subprocess.run([sys.executable, "-B", "inputs.py", directory], check=True)
    if options.piece == "check":
        subprocess.run([sys.executable, "-B", "check.py", directory], check=True)
    else:
        output = source / "result.json"
        subprocess.run([sys.executable, "-B", "transport.py", options.piece, directory, str(output)],
                       check=True, timeout=650)
        name = "regulator" if options.piece == "assemble" else options.piece
        cert = Path(name + ".json")
        if options.record:
            output.replace(cert)
        else:
            assert output.read_bytes() == cert.read_bytes(), f"{name} certificate mismatch"
        print(f"PASS: {options.piece} certificate")
