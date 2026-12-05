"""Canonical coefficient/twist candidates and their bounded holdout payloads."""

from itertools import product
import hashlib
import json


def candidates():
    for scalar in range(1, 5):
        for ratios in product(range(1, 5), repeat=3):
            for twist in range(4):
                holdout = scalar in (3, 4)
                yield scalar, ratios, twist, holdout


def native_input():
    return "".join(
        " ".join(
            map(str, [scalar, *[scalar * r % 5 for r in ratios], twist, int(holdout)])
        )
        + "\n"
        for scalar, ratios, twist, holdout in candidates()
    )


def payloads(labels):
    parts = {"train": [], "holdout": []}
    for (scalar, ratios, twist, holdout), rank in zip(
        candidates(), labels, strict=True
    ):
        expected = rank == 0
        assert expected == (ratios == (2, 3, 4) and twist == 3)
        rows = parts["holdout" if holdout else "train"]
        rows.append(
            {
                "id": len(rows),
                "values": [
                    sum(a != b for a, b in zip(ratios, (2, 3, 4), strict=True)),
                    twist,
                    scalar,
                ],
                "expected": expected,
            }
        )
    out = {}
    summary = {}
    for partition, rows in parts.items():
        assert len(rows) == 512
        header = {
            "schema": "ergodis-campaign-data-v0",
            "presentation": partition,
            "problem": "sym5-quotient-equivariance",
            "fields": ["wrong_ratio_count", "twist_mod4", "scalar"],
            "rows": len(rows),
        }
        content = "".join(json.dumps(row) + "\n" for row in [header, *rows]).encode()
        name = f"equivariance-{partition}.jsonl"
        out[name] = content
        summary[name] = {
            "bytes": len(content),
            "sha256": hashlib.sha256(content).hexdigest(),
            "rows": len(rows),
            "positive": sum(r["expected"] for r in rows),
        }
    return out, summary
