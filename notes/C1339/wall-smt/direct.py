"""Check the uneliminated five-variable SMT control, including its adverse shift."""
import json
from pathlib import Path
import subprocess
import sys

request = {"id": "worked-box", "smt": Path(__file__).with_suffix(".smt2").read_text()}
payload = subprocess.check_output([sys.argv[1], "--certificates"],
                                  input=json.dumps(request) + "\n", text=True)
response = json.loads(payload)
hit, miss = response["checks"]
assert response["id"] == request["id"] and hit["verified"] and miss["verified"]
assert hit["status"] == "sat" and miss["status"] == "unsat" and miss["farkas_count"] > 0
assert hit["model"] == dict(a=32, b=80, c=64, d=16, t=-64)
print(json.dumps({"scaled_model": hit["model"], "tent": 192 - abs(hit["model"]["t"]),
                  "shifted_farkas_nodes": miss["farkas_count"]}, sort_keys=True))
