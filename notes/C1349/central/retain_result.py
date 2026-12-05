"""Extract the terminal records and verify both sums against the original run."""
from pathlib import Path
import subprocess
import sys

source, target = (Path(arg).resolve() for arg in sys.argv[1:])
merge = Path(__file__).with_name("merge_shards.py")
merge_args = ["93077791", "1890058240", "0", "500000000", "780000000",
              "1005000000", "1228000000", "1450000000", "1672000000",
              "1890058241"]

def result(directory):
    return subprocess.check_output([sys.executable, str(merge), str(directory),
                                    *merge_args], text=True)

expected = result(source)
target.mkdir()
for label in ["small", *(f"shard-{i}" for i in range(7))]:
    name = f"{label}.log"
    lines = (source / name).read_text().splitlines()
    keep = [s for s in lines if s.startswith(("STREAM cutoff=", "STREAM large_primes=",
                                               "STREAM sum[", "POINT_ORDER "))]
    (target / name).write_text("\n".join(keep) + "\n")
    timing = f"{label}.time"
    (target / timing).write_text((source / timing).read_text())
if result(target) != expected:
    raise SystemExit("Retained terminal records changed the merged result.")
(target / "merged.txt").write_text(expected)
print(expected, end="")
