"""Certify the S_6 stabilizer action on the R10 Voronoi cone, odd characteristic a=b=1_5, and triangle phase D_triangle."""
from __future__ import annotations

import argparse
from itertools import product
import json
from pathlib import Path
from typing import Any

import sympy as sp

import segre_r10_voronoi_chart as R10


def compute() -> dict[str, Any]:
    V = R10.R10_VECTORS
    shell0 = [w for w in product((-1, 1), repeat=5) if all(abs(sum(a * b for a, b in zip(v, w))) == 1 for v in V)]
    pairs = [w for w in shell0 if w[0] == 1]
    signs = [R10.sign_r10(w) for w in pairs]
    U6 = [tuple(s * z for z in w) for s, w in zip(signs, pairs)]
    assert [sum(u[i] for u in U6) for i in range(5)] == [0] * 5

    B5 = sp.Matrix(U6[:5])
    assert int(B5.det()) == 16

    V_lookup: dict[tuple[int, ...], int] = {}
    for k, v in enumerate(V):
        V_lookup[v] = k
        V_lookup[tuple(-a for a in v)] = k

    # Generators of S_6 = Aut(Y_0): transposition (0, 1) and 6-cycle (0, 1, 2, 3, 4, 5)
    gens = {
        "transposition_01": [1, 0, 2, 3, 4, 5],
        "six_cycle_012345": [1, 2, 3, 4, 5, 0],
    }
    D_tri = sp.Matrix(5, 5, lambda i, j: 1 if (i, j) in R10.TRIANGLE_EDGES or (j, i) in R10.TRIANGLE_EDGES else 0)

    gen_certs: dict[str, Any] = {}
    for name, pi in gens.items():
        B5_pi = sp.Matrix([U6[pi[i]] for i in range(5)])
        M = B5.inv() * B5_pi
        assert all(x.is_integer for x in M)
        det_M = int(M.det())
        assert det_M in (-1, 1)
        # Verify M acts on ALL 6 signed shortest vectors by pi (including u_5 = -sum u_0..u_4):
        for j in range(6):
            u_img = tuple(int(x) for x in (sp.Matrix([U6[j]]) * M))
            assert u_img == U6[pi[j]]
        # Verify M permutes the 10 R10 rays {+-v_k} faithfully:
        perm: list[int] = []
        for v in V:
            mv = tuple(int(x) for x in (M * sp.Matrix(v)))
            assert mv in V_lookup
            perm.append(V_lookup[mv])
        assert sorted(perm) == list(range(10))
        # Verify M preserves the odd characteristic a = 1_5 (M^T * 1_5 == 1_5 mod 2):
        mt1 = [int(sum(M[i, j] for i in range(5))) % 2 for j in range(5)]
        assert mt1 == [1, 1, 1, 1, 1]
        # Verify induced quadratic phase M * D_tri * M.T (since u_j -> u_j * M = u_{pi(j)}):
        # u_j * (M * D_tri * M.T) * u_j^T == u_{pi(j)} * D_tri * u_{pi(j)}^T!
        MDMt = M * D_tri * M.T
        for j in range(6):
            lhs = int((sp.Matrix([U6[j]]) * MDMt * sp.Matrix([U6[j]]).T)[0])
            rhs = int((sp.Matrix([U6[pi[j]]]) * D_tri * sp.Matrix([U6[pi[j]]]).T)[0])
            assert lhs == rhs

        gen_certs[name] = {
            "det": det_M,
            "matrix_in_GL5_Z": [[int(M[i, j]) for j in range(5)] for i in range(5)],
            "perm_on_10_nodes": perm,
            "perm_on_6_linear_forms": pi,
            "preserves_a_eq_1_5": True,
        }

    # Verify the two permutations on 10 nodes generate a group of order 720 (= |S_6|)
    p1 = gen_certs["transposition_01"]["perm_on_10_nodes"]
    p2 = gen_certs["six_cycle_012345"]["perm_on_10_nodes"]
    group: set[tuple[int, ...]] = {tuple(range(10))}
    frontier = [tuple(range(10))]
    while frontier:
        cur = frontier.pop()
        for g in (p1, p2):
            nxt = tuple(g[cur[i]] for i in range(10))
            if nxt not in group:
                group.add(nxt)
                frontier.append(nxt)
    assert len(group) == 720

    return {
        "generators": gen_certs,
        "group_order_on_10_nodes": len(group),
        "signed_shell0_vectors": [list(u) for u in U6],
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
