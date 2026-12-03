"""Replay the graded ranks over the independent native kernel's field F_349."""
import json
import os
from pathlib import Path
import struct
import subprocess
import sys

certificate = json.loads(Path("notes/C1313/cm-cube.json").read_text())
expected = [rank for rank in certificate["ranks"] if rank]
observed = []
for line in sys.stdin:
    matrix = json.loads(line)
    rows, columns = len(matrix), len(matrix[0])
    data = b"".join(struct.pack(f"<{columns}H", *(x % 349 for x in row))
                    for row in matrix)
    command = [os.environ.get("ERGODIS_TOOLS", "ergodis-tools"), "miller-grid-rank",
               "--rows", str(rows), "--columns", str(columns)]
    certificate = json.loads(subprocess.run(command, input=data, capture_output=True,
                                            check=True).stdout)
    observed.append(certificate["rank"])
if observed != expected:
    raise SystemExit(f"rank disagreement: {observed} versus {expected}")
print(json.dumps({"prime": 349, "ranks": observed, "rank": sum(observed)}))
