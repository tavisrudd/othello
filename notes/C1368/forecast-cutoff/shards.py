"""Compare a small complete independent trace check to resumable subranges."""
import json
import os
from pathlib import Path
import re
import subprocess

tool = os.environ.get("ERGODIS_TOOLS", Path.home()/".cache/ergodis/target/ergodis-private/release/ergodis-tools")
curve = "0,0,0,26136,20555964"
def check(lo, hi):
    out = subprocess.check_output([tool, "symmetric-power-l", "ap", "--curve", curve,
                                  "--range", str(lo), str(hi), "--verify", "--threads", "2"], text=True)
    line, digest = out.strip().splitlines()
    assert line.startswith(f"range={lo}..{hi} ")
    fields = dict(item.split("=") for item in line.split())
    counts = {k:int(fields[k]) for k in ("primes","bad","proved","sum_ap","sum_ap2")}
    assert counts["primes"] == counts["proved"]
    match = re.fullmatch("stream_sha256=([0-9a-f]{64})",digest)
    assert match
    return {"range":[lo,hi],**counts,"stream_sha256":match[1]}

edges = [0,513,1009,4096]
pieces = [check(a,b) for a,b in zip(edges,edges[1:])]
full = check(edges[0],edges[-1])
for field in ("primes","bad","proved","sum_ap","sum_ap2"):
    assert sum(part[field] for part in pieces) == full[field]
assert full["bad"] == 4
print(json.dumps({"curve":curve,"control":full,"shards":pieces},indent=2))
