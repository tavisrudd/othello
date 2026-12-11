"""Square-order Paley minimum dual supports (F_p-sublines), signed sparse eigenvector lifts, and tight frames."""
from __future__ import annotations

import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from typing import Any

import numpy as np

from field import Field
from modular import null, rank, rref, same
import paley


def compute(paley_data: dict[str, Any] | None = None) -> dict[str, Any]:
    if paley_data is None:
        paley_data = paley.compute()
    cert: dict[str, Any] = {}
    for p, poly in ((3, [1, 0]), (5, [2, 0]), (7, [1, 0])):
        F = Field(p, 2, poly)
        q = p * p
        R = np.array(paley_data[str(q)]["code_generator"], dtype=np.int64)
        lines: set[tuple[int, ...]] = set()
        for a in range(q):
            for b in range(1, q):
                lines.add(tuple(sorted({int(F.add[a, F.mul[b, t]]) for t in range(p)} | {q})))
        assert len(lines) == p * (p + 1)
        for a in range(q):
            for r in range(1, p):
                lines.add(tuple(np.flatnonzero(F.pow(F.sub[a], p + 1) == r).tolist()))
        assert len(lines) == p * (p * p + 1) and {len(t) for t in lines} == {p + 1}
        triples = Counter(t for L in lines for t in combinations(L, 3))
        assert len(triples) == (q + 1) * q * (q - 1) // 6 and set(triples.values()) == {1}

        z = F.pow(F.sub, (q - 1) // 2)
        C = np.ones((q + 1, q + 1), dtype=np.int64)
        C[:q, :q] = np.where(z == p - 1, -1, z)
        C[q, q] = 0

        lifts: dict[int, list[np.ndarray]] = {-1: [], 1: []}
        words: list[dict[str, Any]] = []
        for L in sorted(lines):
            v = null(R[:, L], p)
            assert v.shape == (1, p + 1) and np.all(v)
            a, b, c = L[:3]
            sgn = int(C[a, b] * C[b, c] * C[c, a])
            w = np.zeros(q + 1, dtype=np.int64)
            w[list(L)] = sgn * C[a, list(L)]
            w[a] = 1
            assert np.array_equal(C @ w, sgn * p * w) and same([w[list(L)]], v, p)
            lifts[sgn].append(w)
            words.append(
                {
                    "coefficients": v[0].tolist(),
                    "eigenvalue": sgn * p,
                    "real_lift": w.tolist(),
                    "support": list(L),
                }
            )

        if p == 3:
            found = {L for L in combinations(range(q + 1), p + 1) if rank(R[:, L], p) < p + 1}
            assert found == lines and all(rank(R[:, T], p) == p for T in combinations(range(q + 1), p))
            support_test_mode = "exhaustive_210_four_subsets"
        else:
            rng = np.random.default_rng(p)
            for _ in range(2000):
                L = tuple(sorted(rng.choice(q + 1, p + 1, replace=False).tolist()))
                assert (rank(R[:, L], p) < p + 1) == (L in lines)
            support_test_mode = f"seeded_2000_samples_seed_{p}"

        U = {sgn: np.array(rows, dtype=np.int64) for sgn, rows in lifts.items()}
        for sgn, A in U.items():
            assert len(A) == p * (q + 1) // 2
            assert np.array_equal(2 * A.T @ A, p * (p + 1) * np.eye(q + 1, dtype=np.int64) + sgn * (p + 1) * C)
        ranks = {sgn: rank(A, p) for sgn, A in U.items()}
        assert all(ranks[sgn] == (q + 1) // 2 for sgn in U)
        assert not np.any(U[-1] @ U[1].T % p)
        assert same(np.vstack((U[-1], U[1])), null(R, p), p)
        assert all(rank(np.vstack((A, R)), p) == ranks[sgn] for sgn, A in U.items())
        assert all(rank(rref(A, p)[0] @ rref(A, p)[0].T, p) == (p - 1) ** 2 // 4 for A in U.values())

        cert[str(p)] = {
            "css_parameters": [q + 1, (p - 1) ** 2 // 2, p + 1],
            "min_dual_words": (p - 1) * len(lines),
            "minimum_word_lines": words,
            "ranks_of_sparse_lifts": {str(k): int(val) for k, val in sorted(ranks.items())},
            "support_test_mode": support_test_mode,
            "supports": len(lines),
        }
    return cert


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="Output JSON path")
    args = parser.parse_args()
    data = compute()
    text = json.dumps(data, sort_keys=True, indent=2) + "\n"
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
