"""Validate worker coverage and merge the two numerical central sums."""
from math import fsum, isfinite
from pathlib import Path
import re
import sys

directory = Path(sys.argv[1])
expected_prime_count, limit, *boundaries = map(int, sys.argv[2:])
jobs = [("small", 0, limit + 1, 1)]
jobs += [
    (f"shard-{index}", start, stop, 0)
    for index, (start, stop) in enumerate(zip(boundaries, boundaries[1:]))
]
if boundaries[0] != 0 or boundaries[-1] != limit + 1 or any(
    start >= stop for start, stop in zip(boundaries, boundaries[1:])
):
    raise SystemExit("Invalid partition")

parts = []
total_primes = 0
for label, start, stop, small in jobs:
    log = (directory / f"{label}.txt").read_text()
    timing = (directory / f"{label}.time").read_text()
    if not timing.rstrip().endswith("status=0"):
        raise SystemExit(f"Failed worker {label}")
    description = (
        f"STREAM cutoff={limit} prime_start={start} prime_stop={stop}"
        f" small_only={small} sums=2"
    )
    if log.splitlines().count(description) != 1:
        raise SystemExit(f"Invalid worker description for {label}")
    counts = re.findall(r"^STREAM large_primes=(\d+)$", log, re.MULTILINE)
    if len(counts) != 1 or (small and counts != ["0"]):
        raise SystemExit(f"Invalid prime count for {label}")
    total_primes += int(counts[0])
    values = re.findall(r"^STREAM sum\[([01])\]=(\S+)$", log, re.MULTILINE)
    if [index for index, _ in values] != ["0", "1"]:
        raise SystemExit(f"Invalid partial sums for {label}")
    part = [float(text) for _, text in values]
    if not all(map(isfinite, part)):
        raise SystemExit(f"Nonfinite partial sum for {label}")
    parts.append(part)

if total_primes != expected_prime_count:
    raise SystemExit(f"Expected {expected_prime_count} large primes, got {total_primes}")
sums = [fsum(terms) for terms in zip(*parts)]
print(f"cutoff={limit} large_primes={total_primes} ordinary={sums[0]:.17g} wiggle={sums[1]:.17g}")
