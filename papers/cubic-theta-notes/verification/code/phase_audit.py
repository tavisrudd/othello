"""Exhaustive Gaussian-integer check of all 1024 * 496 binary phase/odd-characteristic pairs."""
from __future__ import annotations

import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from typing import Any

from theta import points

E = list(combinations(range(5), 2))
U = ((1, 0), (0, 1), (-1, 0), (0, -1))


def gradient(terms: list[tuple[tuple[int, ...], tuple[int, ...], int]], b: int) -> bool:
    g = [[0, 0] for _ in range(6)]
    for w, n, k in terms:
        a, c = U[(k + 2 * sum((b >> i & 1) * n[i] for i in range(5))) % 4]
        for i, z in enumerate(w):
            g[i][0] += a * z
            g[i][1] += c * z
    return not any(a or c for a, c in g)


def leading(a: int) -> list[tuple[tuple[int, ...], tuple[int, ...]]]:
    half = [i for i in range(5) if a >> i & 1]
    if len(half) % 2:
        half.append(5)
    vectors: list[tuple[tuple[int, ...], tuple[int, ...]]] = []
    for neg in combinations(half, len(half) // 2):
        w = tuple(-1 if i in neg else 1 if i in half else 0 for i in range(6))
        n = tuple((w[i] - (a >> i & 1)) // 2 for i in range(5))
        vectors.append((w, n))
    return vectors


def make_terms(
    vectors: list[tuple[tuple[int, ...], tuple[int, ...]]],
    edges: list[tuple[int, int]],
    da: list[int],
) -> list[tuple[tuple[int, ...], tuple[int, ...], int]]:
    return [
        (w, n, (2 * sum(n[i] * n[j] for i, j in edges) + sum(da[i] * n[i] for i in range(5))) % 4)
        for w, n in vectors
    ]


def compute() -> dict[str, Any]:
    shells: list[list[tuple[int, ...]]] = [[], [], []]
    for w in points(6, 0, 22):
        k = (sum(z * z for z in w) - 6) // 8
        shells[k].append(w)
    assert [len(s) for s in shells] == [20, 60, 180]

    survivors: list[list[int]] = []
    tested = 0
    by_size: Counter[int] = Counter()
    lead = {a: leading(a) for a in range(1, 32)}
    for D in range(1 << 10):
        edges = [e for k, e in enumerate(E) if D >> k & 1]
        for a, vs in lead.items():
            da = [sum((a >> j & 1) for j in range(5) if tuple(sorted((i, j))) in edges) for i in range(5)]
            tt = make_terms(vs, edges, da)
            for b in range(32):
                if (a & b).bit_count() % 2 != 1:
                    continue
                tested += 1
                if gradient(tt, b):
                    by_size[a.bit_count()] += 1
                    survivors.append([D, a, b])

    assert tested == 1024 * 496 and len(survivors) == 12
    for D, a, b in survivors:
        edges = [e for k, e in enumerate(E) if D >> k & 1]
        deg = [sum(i in e for e in edges) for i in range(5)]
        assert a == 31 and b == 31 and len(edges) == 5 and deg == [2] * 5
        for shell in shells[1:]:
            assert gradient(
                make_terms([(w, tuple((z - 1) // 2 for z in w[:5])) for w in shell], edges, deg),
                b,
            )

    return {
        "by_half_count": {str(k): int(v) for k, v in sorted(by_size.items())},
        "next_shells_verified": [len(s) for s in shells[1:]],
        "survivors": survivors,
        "tested": tested,
    }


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
