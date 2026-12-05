"""Train on one prime and check all eight withheld labels at the other prime."""
from pathlib import Path
import runpy
import sys

native, runner, work = map(Path, sys.argv[1:])
partitions = {"train": [], "holdout": []}
for line in native.read_text().splitlines():
    if not line.startswith("test "):
        continue
    prime, mark, kind, repeated, rank, dimension = map(int, line.split()[1:])
    rows = partitions["train" if prime == 3 else "holdout"]
    rows.append({"id": len(rows), "values": [kind, repeated], "expected": rank == dimension})
assert all(len(rows) == 8 for rows in partitions.values())
driver = Path(__file__).resolve().parent.parent / "frame-content/evolve.py"
runpy.run_path(str(driver))["run_holdout"](runner, work, partitions, "primitive-chordal-resultant",
                                          ["polynomial_kind", "repeated_zero"], "chordal")
