"""Independently verify recorded GHZ strategy tables in both XOR and (Z/4)^r ring predicates."""
from __future__ import annotations

import json
from pathlib import Path


def verify(r: int, tables: list[list[int]]) -> int:
    N = 1 << r
    assert len(tables) == 3 and all(len(f) == N for f in tables)
    assert all(0 <= a < N for f in tables for a in f)
    wins = 0
    for x in range(N):
        for y in range(N):
            z = x ^ y
            win = (tables[0][x] ^ tables[1][y] ^ tables[2][z]) == (x | y | z)
            ring_win = all(
                sum(((q >> i) & 1) + 2 * ((f[q] >> i) & 1) for q, f in zip((x, y, z), tables)) % 4 == 0
                for i in range(r)
            )
            assert win == ring_win
            wins += win
    return wins


def compute(data_dir: Path | None = None) -> dict:
    if data_dir is None:
        data_dir = Path(__file__).resolve().parent.parent / "data"
    witnesses = []
    for r in range(3, 7):
        log = (data_dir / f"ghz_r{r}.txt").read_text(encoding="utf-8").strip().splitlines()[-1]
        head, *parts = log.split("|")
        expected = int(head.split()[1].split("/")[0])
        tables = [list(map(int, part.split())) for part in parts]
        wins = verify(r, tables)
        assert wins == expected
        N = 1 << r
        witnesses.append({
            "rank": r,
            "wins": wins,
            "questions": N * N,
            "rate_rth_power": f"{wins}/{N * N}",
            "rate_lower_bound": round((wins / (N * N)) ** (1.0 / r), 12),
            "growth_base_lower_bound": round(wins ** (1.0 / r), 12),
            "heights": tables,
        })
    return {
        "schema": "c1444-ghz-witnesses-v1",
        "witnesses": witnesses,
    }


if __name__ == "__main__":
    print(json.dumps(compute(), sort_keys=True, indent=2))
