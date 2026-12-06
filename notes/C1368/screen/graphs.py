"""Run the published fixed-line interfaces with this fibre's parameters."""
from pathlib import Path
import runpy
import sys
sys.dont_write_bytecode = True

import fibre
bundle = Path(__file__).resolve().parents[3] / "papers/sym5-fano-family/verification/fibre-9-5/graphs"
commands = {"geometry": "geometry/check.py", "marking": "measure/marked_sums.py",
            "transport": "transport/verify.py"}
command = sys.argv.pop(1)
if command == "marking" and "--seed" in sys.argv:
    raise ValueError("this screen uses only u = 3")
runpy.run_path(str(bundle / commands[command]), run_name="__main__")
