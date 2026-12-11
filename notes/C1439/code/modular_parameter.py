"""Independent classical j(6*tau) eta check and integral inverse of -h/27 through q^36."""
from __future__ import annotations

import argparse
import json
from math import comb
from pathlib import Path
from typing import Any

N = 36


def mul(a: list[int], b: list[int], n: int = N) -> list[int]:
    return [
        sum(a[j] * b[i - j] for j in range(max(0, i - len(b) + 1), min(i, len(a) - 1) + 1))
        for i in range(n + 1)
    ]


def powser(a: list[int], k: int) -> list[int]:
    v = [1] + [0] * N
    for _ in range(k):
        v = mul(v, a)
    return v


def inv(a: list[int]) -> list[int]:
    assert a[0] == 1
    v = [1]
    for i in range(1, N + 1):
        v.append(-sum(a[j] * v[i - j] for j in range(1, i + 1)))
    return v


def shift(a: list[int], k: int) -> list[int]:
    return [0] * k + a[: N + 1 - k]


def add(a: list[int], b: list[int]) -> list[int]:
    return [x + y for x, y in zip(a, b)]


def euler(d: int, k: int) -> list[int]:
    v = [1] + [0] * N
    for i in range(d, N + 1, d):
        a = [0] * (N + 1)
        for j in range(k + 1):
            if j * i <= N:
                a[j * i] = (-1) ** j * comb(k, j)
        v = mul(v, a)
    return v


def compute() -> dict[str, Any]:
    U = mul(euler(2, 12), inv(euler(6, 12)))
    V = add(U, shift([27] + [0] * N, 2))
    W = add(U, shift([3] + [0] * N, 2))
    J = mul(mul(V, powser(W, 3)), inv(U))

    E4 = [1] + [0] * N
    for i in range(6, N + 1, 6):
        k = i // 6
        E4[i] = 240 * sum(d**3 for d in range(1, k + 1) if k % d == 0)
    J2 = mul(powser(E4, 3), inv(euler(6, 24)))
    assert J == J2

    f = shift(mul(euler(6, 6), inv(euler(2, 6))), 1)  # -h/27
    v = [0] * (N + 1)
    v[1] = 1
    for k in range(2, N + 1):
        total = sum(f[j] * powser(v, j)[k] for j in range(2, k + 1) if f[j])
        v[k] = -total
    composed = [0] * (N + 1)
    for k, c in enumerate(f):
        if c:
            composed = add(composed, [c * x for x in powser(v, k)])
    assert composed == [0, 1] + [0] * (N - 1)

    return {
        "degree": N,
        "inverse": v,
        "minus_h_over_27": f,
        "q6j": J,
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
