"""Test the predicted Jacobian-rank locus on the rational parameter line."""
import argparse
import json
from pathlib import Path
import os
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
PAPER = HERE.parents[2] / "papers/sym5-fano-heights/verification"
sys.path.insert(0, str(PAPER / "exceptional-open"))
from pencil import COLUMNS, PRIME, combine, matrices


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    library = Path(os.environ["ERGODIS_RLIB"])
    left, right = matrices()
    training = {0, 1, 3, 4, 6, 7}
    rows = {"train": [], "holdout": []}
    parameters = []
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        driver = root / "rank"
        subprocess.run([
            "rustc", "--edition=2024", "-O", str(PAPER / "geometry/eleven_rank.rs"),
            "--extern", f"ergodis={library}", "-L", f"dependency={library.parent}",
            "-o", str(driver),
        ], check=True)
        for index in range(PRIME + 1):
            at_infinity = index == PRIME
            matrix = right if at_infinity else combine(left, right, index)
            payload = " ".join(str(entry) for row in matrix for entry in row)
            rank = int(subprocess.check_output([driver], input=payload, text=True))
            # The degree-six homogeneous form has unit value at infinity.
            t = index
            value = (7 if at_infinity else t*(t+6)*(t*t-3*t-9)*(7*t*t+3*t+9)) % PRIME
            stage = "train" if index in training else "holdout"
            rows[stage].append({"id": index, "values": [value], "expected": rank == COLUMNS})
            parameters.append({"parameter": "infinity" if at_infinity else index,
                               "rank": rank, "factor_value": value, "partition": stage})

        data = root / "data"
        data.mkdir()
        for stage, observations in rows.items():
            header = {"schema": "ergodis-campaign-data-v0", "presentation": stage,
                      "problem": "pencil-rank", "fields": ["factor_value"],
                      "rows": len(observations)}
            (data / f"pencil-{stage}.jsonl").write_text(
                "".join(json.dumps(item) + "\n" for item in [header, *observations])
            )
        result = subprocess.check_output([
            os.environ["EVOLVE_RUNNER"], "evolve", "blind-holdout",
            "--data-dir", str(data), "--run-root", str(root / "run"),
        ], text=True, timeout=30)
        experiment = json.loads(result)["corpora"][0]
    assert experiment["holdout_perfect"] == 1
    assert all((p["factor_value"] != 0) == (p["rank"] == COLUMNS) for p in parameters)
    summary = {"field": PRIME, "parameters": parameters,
               "evolve": {key: experiment[key] for key in
                          ("training_rows", "holdout_rows", "holdout_perfect", "proposed_plan")}}
    output = json.dumps(summary, indent=2, sort_keys=True) + "\n"
    if args.check:
        if output != (HERE / "output.json").read_text():
            raise SystemExit("rational-parameter control differs")
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
