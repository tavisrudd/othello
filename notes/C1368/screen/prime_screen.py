"""Ask the native character census for each smooth split reduction at u=3."""
import json
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
root = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(root / "notes/C1331/k1-native"))
from trace import elliptic_traces

rpc = Path(sys.argv[1])
rows = []
for p in range(5, 4001):
    if any(p % d == 0 for d in range(2, math.isqrt(p) + 1)):
        continue
    # Exclude singular pencils and collision with the %7 detector characteristic.
    if (6 * 7 * 11 * 19) % p == 0 or pow(-171 % p, (p-1)//2, p) != 1:
        continue
    n = p + 1 - elliptic_traces(rpc, p, {"minimal": (26136, 20555964)})["minimal"]
    rows.append([p, n])
print(json.dumps(rows, separators=(",", ":")))
