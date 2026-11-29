"""Supply the stored lower-bound moves to the independent GAP orbit check."""

import argparse
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("q", type=int, choices=(29, 31))
    p.add_argument("gap")
    args = p.parse_args()
    data = json.loads((HERE / f"lower-{args.q}.json").read_bytes())
    roots = [[t["seed"], t["rows"]] for t in data["roots"]]
    script = (
        f'Read("coverage.g");;\nAudit({args.q},{json.dumps(roots)});\nQUIT_GAP(0);\n'
    )
    out = subprocess.run(
        [args.gap, "-A", "-b", "-q", "--quitonbreak"],
        cwd=HERE,
        input=script,
        text=True,
        check=True,
        capture_output=True,
    )
    assert f"Order {args.q}:" in out.stdout and not out.stderr, (out.stdout, out.stderr)
    print(out.stdout.strip())
