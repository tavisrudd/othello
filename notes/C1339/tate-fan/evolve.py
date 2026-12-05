"""Run a labeled support/sign holdout for the hyperplanes at the half vertex."""

import hashlib
from itertools import combinations, product
import json
from pathlib import Path
import subprocess
import sys


def run_holdout(runner, root, partitions, fields, problem, prefix):
    data = root / "data"
    data.mkdir()
    inputs = {}
    for partition, rows in partitions.items():
        header = {
            "schema": "ergodis-campaign-data-v0",
            "presentation": partition,
            "problem": problem,
            "fields": fields,
            "rows": len(rows),
        }
        payload = "".join(json.dumps(row) + "\n" for row in [header, *rows]).encode()
        name = f"{prefix}-{partition}.jsonl"
        (data / name).write_bytes(payload)
        inputs[name] = {"bytes": len(payload), "sha256": hashlib.sha256(payload).hexdigest()}

    result = subprocess.check_output(
        [runner, "evolve", "blind-holdout", "--data-dir", data, "--run-root", root / "run"],
        text=True,
        timeout=30,
    )
    experiment = json.loads(result)["corpora"][0]
    return {
        "input_files": inputs,
        "native_label_counts": {
            partition: {"active": sum(row["expected"] for row in rows), "rows": len(rows)}
            for partition, rows in partitions.items()
        },
        "evolve": {
            key: experiment[key]
            for key in ("training_rows", "holdout_rows", "holdout_perfect", "proposed_plan")
        },
    }


def main(native, runner, root):
    fields = ["support_size", "negative_count"]
    normal_data = []
    for size in (1, 2, 3):
        for support in combinations(range(5), size):
            for signs in product((1, -1), repeat=size - 1):
                normal = [0] * 5
                for axis, sign in zip(support, (1, *signs), strict=True):
                    normal[axis] = sign
                normal_data.append((support, signs, normal))

    text = "".join(" ".join(map(str, normal)) + "\n" for _, _, normal in normal_data)
    residues = subprocess.check_output([native, "activity"], input=text, text=True)
    partitions = {"train": [], "holdout": []}
    for number, ((support, signs, _), residue) in enumerate(
        zip(normal_data, residues.splitlines(), strict=True)
    ):
        partition = "train" if 0 in support else "holdout"
        partitions[partition].append(
            {"id": number, "values": [len(support), signs.count(-1)], "expected": residue == "0"}
        )

    summary = run_holdout(
        runner, root, partitions, fields, "half-vertex-activity", "signed"
    )
    assert summary["evolve"]["holdout_perfect"] == 1
    summary["label"] = "Ergodis computes rank zero of the doubled normal value modulo two"
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve())
