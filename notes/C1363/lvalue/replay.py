#!/usr/bin/env python3
"""C1363: certify L^(k)(Sym^5 E, 3), k <= 2, for E = [0,0,0,-72,-36] (fibre u = 9/5).

Adapted from ergodis-private notes/C1624/gate-fibre/replay.py.  Runs the merged
ergodis-private kernel (symmetric-power-l, flint feature) with the PARI-imported local
data in sym5.local, at the smoothings t0 = 1 and t0 = 5/4, and prints a canonical JSON
summary of the enclosures read from the kernel output.

  python3 replay.py value BIN OUT.cert --cutoff 100000000 --bits 3 --threads 8 > value.json
  python3 replay.py check BIN OUT.cert --cutoff 100000000 --bits 3 --threads 8 > check.json
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
LOCAL = HERE / "sym5.local"
CURVE = "0,0,0,-72,-36"
SMOOTHING = ("1", "1.25")
LINE = re.compile(r"derivative order=([012]) t0=([0-9.]+) L=\[([^,]+),([^\]]+)\]")


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("value", "check"))
    parser.add_argument("binary", type=Path)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--cutoff", type=int, required=True)
    parser.add_argument("--bits", type=int, required=True)
    parser.add_argument("--threads", type=int, default=8)
    args = parser.parse_args()
    command = [str(args.binary.resolve()), "symmetric-power-l", args.action,
               "--curve", CURVE, "--local", str(LOCAL),
               "--cutoff", str(args.cutoff), "--twice-s", "6",
               "--bits", str(args.bits), "--threads", str(args.threads),
               "--derivative-order", "2", "--certificate", str(args.certificate.resolve())]
    for t in SMOOTHING:
        command[-2:-2] = ["--smoothing", t]
    output = subprocess.run(command, check=True, text=True, stdout=subprocess.PIPE).stdout
    lines = output.splitlines()
    if args.action == "check" and not {"check=pass", "replay=identical"} <= set(lines):
        raise ValueError("incomplete certificate replay")
    rows, tails = {}, []
    for line in lines:
        if line.startswith("derivative "):
            m = LINE.fullmatch(line)
            if not m or (m[1], m[2]) in rows:
                raise ValueError(f"unexpected derivative record {line}")
            rows[(m[1], m[2])] = [m[3], m[4]]
        if line.startswith("arm "):
            tails.append(line.split(" sum=")[0] + " " + line.split("] ", 1)[1])
    if len(rows) != 6:
        raise ValueError(f"expected 6 enclosures, got {sorted(rows)}")
    summary = {
        "certificate_sha256": digest(args.certificate), "local_sha256": digest(LOCAL),
        "curve": [0, 0, 0, -72, -36], "fibre_u": "9/5", "sym_power": 5, "twice_s": 6,
        "cutoff": args.cutoff, "bits": args.bits, "smoothing": list(SMOOTHING),
        "ordinary_derivatives": {f"order={k} t0={t}": v for (k, t), v in sorted(rows.items())},
        "arm_rounding_and_tail_bounds": tails,
    }
    print(json.dumps(summary, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
