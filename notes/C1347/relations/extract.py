"""Extract PARI's relation exponents and compare factor-base labels by prime ideal."""
import argparse
from pathlib import Path
import re

args = argparse.ArgumentParser(description=__doc__)
args.add_argument("log", type=Path)
args.add_argument("action_log", type=Path)
args.add_argument("output", type=Path)
args.add_argument("--rows", type=int, help="stop after this many relation records")
args = args.parse_args()
known = {}
for line in args.action_log.read_text().splitlines():
    m = re.fullmatch(r"ideal (\d+) (\[.*\])", line)
    if m:
        known[int(m[1])] = m[2]
assert sorted(known) == list(range(1, 808))
rows = []
labels = set()
sequence = 0
waiting = False
in_base = False
for line in args.log.read_text().splitlines():
    if line.startswith("LIMC = "):
        assert not in_base and line == "LIMC = 6177, LIMC2 = 6177", line
    if line.startswith("KCZ = "):
        assert not in_base and line.startswith("KCZ = 133, KC = 807,"), line
        in_base = True
    m = re.fullmatch(r"\*\*\* Ideal no (\d+): (\[.*\])", line)
    if m:
        index = int(m[1])
        assert known[index] == m[2], f"ideal {index} differs"
        labels.add(index)
    if line.startswith("++++ cglob = "):
        assert in_base and not waiting
        sequence += 1
        assert int(line.split()[-1]) == sequence
        waiting = True
    if line == "rel =" or line.startswith("rel = "):
        assert waiting
        rows.append(line.rstrip())
        waiting = False
        if args.rows == len(rows):
            break
if args.rows is not None and len(rows) != args.rows:
    raise SystemExit("Requested relation prefix is incomplete")
assert not waiting and labels and rows
args.output.write_text("\n".join(rows) + "\n")
print(f"Matched {len(labels)} distinct logged ideal labels. Retained {len(rows)} relations.")
