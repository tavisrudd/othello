"""Exact R10 covector-to-nodal stratification of F_w: D_y F_w(p_ab) = -8 w_ab (y_a + y_b + y_5) and exact lengths 6,7,8,8,9,10."""
from __future__ import annotations

import argparse
from itertools import combinations, permutations, product
import json
from pathlib import Path
from typing import Any

import sympy as sp


def compute() -> dict[str, Any]:
    E5 = list(combinations(range(5), 2))
    R = sp.Matrix(5, 10, lambda i, j: int(i in E5[j]))
    x = sp.symbols("x:5")
    X = list(x) + [-sum(x)]
    w_syms = sp.symbols("w:10")
    # Express general row-sum-zero w using the 5-dim nullspace of R
    t_syms = sp.symbols("u:5")
    ns = R.nullspace()
    w_gen = sum((t_syms[k] * ns[k] for k in range(5)), sp.zeros(10, 1))
    F_gen = sp.expand(-sum(w_gen[k] * X[i] * X[j] * (X[i] + X[j] + 2 * X[5]) for k, (i, j) in enumerate(E5)))
    grad_gen = [sp.diff(F_gen, z) for z in x]

    # 1. Symbolically verify the 4-line identity:
    # For every edge e = (a, b) of K_5, at p_ab = (+1 on {a,b,5}, -1 elsewhere):
    #   F_w(p_ab) = -8 * w_ab
    #   dF_w/dx_r(p_ab) = -8 * w_ab * (1_{r in {a,b}} - 1)   [since y_5 = -sum_{r=0}^4 y_r, so y_a + y_b + y_5 = -sum_{r not in {a,b}} y_r]
    for k, (a, b) in enumerate(E5):
        pt = {x[r]: (1 if r in (a, b) else -1) for r in range(5)}
        assert sp.expand(F_gen.subs(pt) + 8 * w_gen[k]) == 0
        for r in range(5):
            expected_grad = 0 if r in (a, b) else 8 * w_gen[k]
            assert sp.expand(grad_gen[r].subs(pt) - expected_grad) == 0

    # 2. Classify all 9 S_5-orbits of R10 covector zero-strata and certify exact singular scheme lengths mod 13
    # for the 6 irreducible strata (6, 7, 8, 8, 9, 10) and reducibility for the 3 degenerate strata.
    strata = [
        ("dim5_0zeros", (), 6),
        ("dim4_1zero", (0,), 7),
        ("dim3_2zeros_adj", (0, 1), 8),
        ("dim3_2zeros_disj", (0, 7), 8),
        ("dim2_3zeros_tri", (0, 1, 5), 9),
        ("dim2_4zeros_star", (0, 1, 2, 3), None),
        ("dim2_4zeros_path", (0, 1, 4, 9), None),
        ("dim1_4zeros_segre", (0, 1, 5, 7), 10),
        ("dim1_6zeros_4cycle", (0, 1, 2, 3, 4, 9), None),
    ]
    p_mod = 13
    strata_results: list[dict[str, Any]] = []
    for name, Z, expected_nodes in strata:
        M = sp.Matrix.vstack(R, sp.Matrix([[int(j == e) for j in range(10)] for e in Z])) if Z else R
        K = M.nullspace()
        coeffs = [1, 2, 3, 5, 7][: len(K)]
        w = sum((c * v for c, v in zip(coeffs, K)), sp.zeros(10, 1))
        # Verify exact zero set matches Z even mod p_mod!
        w_list = [int(v) for v in w]
        assert tuple(k for k, v in enumerate(w_list) if v == 0) == Z
        if expected_nodes is not None:
            assert all(w_list[k] % p_mod != 0 for k in range(10) if k not in Z)

        F = sp.expand(-sum(w_list[k] * X[i] * X[j] * (X[i] + X[j] + 2 * X[5]) for k, (i, j) in enumerate(E5)))
        fac = sp.factor(F)
        is_red = isinstance(fac, sp.Mul) and sum(1 for arg in fac.args if not arg.is_number) > 1
        if expected_nodes is None:
            assert is_red
            strata_results.append(
                {
                    "dim": len(K),
                    "name": name,
                    "reducible": True,
                    "singular_scheme_length_mod13": None,
                    "w_sample": w_list,
                    "zero_edges": list(Z),
                }
            )
            continue

        assert not is_red
        grad = [sp.diff(F, z) for z in x]
        tot_deg = 0
        for j in range(5):
            subs_map = {x[j]: 1}
            for i in range(j):
                subs_map[x[i]] = 0
            vs = [x[i] for i in range(j + 1, 5)]
            eqs = [sp.expand(f.subs(subs_map)) for f in grad]
            if not vs:
                if all(int(e) % p_mod == 0 for e in eqs):
                    tot_deg += 1
                continue
            g = sp.groebner(eqs, *vs, modulus=p_mod, order="grevlex")
            if list(g) == [1]:
                continue
            assert g.is_zero_dimensional
            lms = [sp.Poly(poly, *vs, modulus=p_mod).LM(order="grevlex") for poly in g]
            max_degs = [
                min(lm[k] for lm in lms if all(lm[m] == 0 for m in range(len(vs)) if m != k))
                for k in range(len(vs))
            ]
            std = sum(
                1
                for exp in product(*(range(d) for d in max_degs))
                if not any(all(exp[k] >= lm[k] for k in range(len(vs))) for lm in lms)
            )
            tot_deg += std
        assert tot_deg == expected_nodes
        strata_results.append(
            {
                "dim": len(K),
                "name": name,
                "reducible": False,
                "singular_scheme_length_mod13": tot_deg,
                "w_sample": w_list,
                "zero_edges": list(Z),
            }
        )

    return {
        "gradient_identity_verified": "D_y F_w(p_ab) = -8 * w_ab * (y_a + y_b + y_5) for all 10 edges (a,b) of K_5",
        "modulus_for_scheme_lengths": p_mod,
        "strata": strata_results,
        "value_identity_verified": "F_w(p_ab) = -8 * w_ab for all 10 edges (a,b) of K_5",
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
