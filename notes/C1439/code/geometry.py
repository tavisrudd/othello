"""Projective smoothness certificate (mod 11) and 6-node cubic linear algebra."""
from __future__ import annotations

import argparse
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path
from typing import Any

import sympy as s

from theta import C


def compute() -> dict[str, Any]:
    x = s.symbols("x:5")
    X = list(x) + [-sum(x)]
    c = s.expand(
        sum(C(i, j) * C(j, k) * C(k, i) * X[i] * X[j] * X[k] for i, j, k in combinations(range(6), 3))
    )
    S = s.expand(sum(z**3 for z in X))
    F = 3 * c + S

    def smooth(p: int) -> list[bool]:
        grad = [s.diff(F, z) for z in x]
        cert: list[bool] = []
        for j in range(5):
            g = s.groebner(
                [f.subs(x[j], 1) for f in grad],
                *[z for i, z in enumerate(x) if i != j],
                modulus=p,
                order="grevlex",
            )
            cert.append(list(g) == [1])
        return cert

    E = list(combinations(range(5), 2))
    R = s.Matrix(5, 10, lambda i, j: int(i in E[j]))
    assert R.rank() == 5
    basis = R.nullspace()
    V: list[str] = []
    for a in basis:
        f = s.expand(-sum(a[k] * X[i] * X[j] * (X[i] + X[j] + 2 * X[5]) for k, (i, j) in enumerate(E)))
        V.append(str(f))
        for i in range(6):
            node = {z: 5 if j == i else -1 for j, z in enumerate(x)}
            assert all(s.diff(f, z).subs(node) == 0 for z in x)
        assert all(f.coeff(x[i], 2).coeff(x[j], 1) == a[k] for k, (i, j) in enumerate(E))

    mons = [s.prod(x[i] for i in t) for t in combinations_with_replacement(range(5), 3)]
    M = s.Matrix(
        [
            [s.diff(f, z).subs({v: 5 if j == i else -1 for j, v in enumerate(x)}) for f in mons]
            for i in range(6)
            for z in x
        ]
    )
    assert M.rank() == 30

    a_pent = [-C(i, j) for i, j in E]
    assert R * s.Matrix(a_pent) == s.zeros(5, 1)

    tested_primes: dict[str, list[bool]] = {}
    chosen_prime: int | None = None
    chosen_cert: list[bool] | None = None
    for p in [7, 11, 13, 17, 19]:
        cert = smooth(p)
        tested_primes[str(p)] = cert
        if all(cert):
            chosen_prime = p
            chosen_cert = cert
            break
    if chosen_prime is None or chosen_cert is None:
        raise AssertionError("no smooth reduction found")

    return {
        "basis": V,
        "edge_constraints_rank": int(R.rank()),
        "node_conditions_rank": int(M.rank()),
        "smooth_chart_unit_ideals": chosen_cert,
        "smooth_prime": chosen_prime,
        "tested_primes": tested_primes,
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
