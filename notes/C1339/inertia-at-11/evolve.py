#!/usr/bin/env python3
import contextlib, io, json, subprocess, sys, tempfile
from pathlib import Path
from math import comb
import check

with tempfile.TemporaryDirectory() as tmp:
    d = Path(tmp)
    data = d / "data"
    data.mkdir()
    for stage, bs in [("train", range(0, 10)), ("holdout", range(10, 20))]:
        rows = []
        for b in bs:
            F = [
                [
                    comb(j, i) * 11 ** (5 - j) * b ** (j - i) if i <= j else 0
                    for j in range(5)
                ]
                for i in range(5)
            ]
            D = [[F[i][j] - 1331 * (i == j) for j in range(5)] for i in range(5)]
            n = check.index([check.A[i] + D[i] for i in range(5)])
            for p in (2, 3, 5, 7):

                def part(x):
                    a = 1
                    while x % p == 0:
                        a *= p
                        x //= p
                    return a

                raw = part(29160)
                fixed = part(n)
                rows.append(
                    {
                        "id": len(rows),
                        "values": [b, p, raw, fixed],
                        "expected": raw == fixed,
                    }
                )
        with (data / f"inertia-{stage}.jsonl").open("w") as f:
            print(
                json.dumps(
                    {
                        "schema": "ergodis-campaign-data-v0",
                        "presentation": stage,
                        "problem": "inertia-saturation",
                        "fields": ["b", "prime", "raw", "fixed"],
                        "rows": len(rows),
                    }
                ),
                file=f,
            )
            for row in rows:
                print(json.dumps(row), file=f)
    result = subprocess.run(
        [
            sys.argv[1],
            "evolve",
            "blind-holdout",
            "--data-dir",
            str(data),
            "--run-root",
            str(d / "run"),
        ],
        capture_output=True,
        text=True,
        check=True,
        timeout=30,
    )
    print(result.stdout, end="")
