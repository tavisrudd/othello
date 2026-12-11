"""Level 2 upgrade for C1439: unconditional 5-adic Raynaud uniformization, order-2 Galois descent at h=+-sqrt(5), and C1440 Hankel bridge."""
from __future__ import annotations

import argparse
from itertools import combinations
import json
from pathlib import Path
from typing import Any

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

import modular_parameter
import theta


def compute(mod_data: dict[str, Any] | None = None) -> dict[str, Any]:
    if mod_data is None:
        mod_data = modular_parameter.compute()
    v: list[int] = mod_data["inverse"]
    assert all(v[k] == 0 for k in range(0, len(v), 2))

    # 1. Exact 5-adic evaluation of q_+ = q(+lambda) where lambda^2 = 5, mod 5^15.
    # Since h(q) = -27*q*prod(1+q^{2n}+q^{4n})^6 is odd, u = -h/27 = -lambda/27 gives
    # q_+ = lambda * sum_{m>=0} (-v[2m+1]) * 5^m / 27^{2m+1}.
    prec = 15
    M = 5**prec
    inv27 = pow(27, -1, M)
    inv27_sq = (inv27 * inv27) % M
    q_over_lam = 0
    p5 = 1
    p27 = inv27
    for m in range(prec + 1):
        idx = 2 * m + 1
        if idx >= len(v):
            break
        q_over_lam = (q_over_lam - v[idx] * p5 * p27) % M
        p5 = (p5 * 5) % M
        p27 = (p27 * inv27_sq) % M
    assert q_over_lam % 5 != 0

    # q_E = q_+^6 = 5^3 * qE_unit (mod 5^{prec+3}); check 5^3 * j(q_E) == 32 * 248^3 (mod 5^15).
    qE_unit = pow(q_over_lam, 6, M)
    j_coeffs = [1, 744, 196884, 21493760, 864299970]
    lhs = pow(qE_unit, -1, M)
    for k, ck in enumerate(j_coeffs[1:], start=1):
        lhs = (lhs + ck * (5 ** (3 * k)) * pow(qE_unit, k - 1, M)) % M
    rhs = (32 * 248**3) % M
    assert lhs == rhs

    # 2. Component group of split Raynaud ppav A_{q_+} over Q_5(sqrt(5)): Z^5 / Q Z^5.
    Q = sp.eye(5) + sp.ones(5, 5)
    S_Q = smith_normal_form(Q, domain=sp.ZZ)
    smith_Q = sorted(abs(int(S_Q[i, i])) for i in range(5))
    assert smith_Q == [1, 1, 1, 1, 6]

    # 3. Exact order-2 Galois descent involution g(x) = 2/x on P^1(F_5): 0<->5, 1<->2, 3<->4.
    g = [5, 2, 1, 4, 3, 0]
    assert [g[g[i]] for i in range(6)] == list(range(6))

    def basis_vec(a: int, b: int) -> list[int]:
        vec = [0] * 5
        if a < 5:
            vec[a] += 1
        if b < 5:
            vec[b] -= 1
        return vec

    M_g = sp.Matrix([basis_vec(g[i], g[5]) for i in range(5)]).T
    assert M_g * M_g == sp.eye(5)
    assert M_g.T * Q * M_g == Q

    D = sp.Matrix(5, 5, lambda i, j: 1 if (i - j) % 5 in (1, 4) else 0)
    K5 = sp.ones(5, 5) - sp.eye(5)
    MDM_mod2 = (M_g.T * D * M_g).applyfunc(lambda x: int(x) % 2)
    comp_mod2 = (K5 - D).applyfunc(lambda x: int(x) % 2)
    assert MDM_mod2 == comp_mod2
    assert [int(MDM_mod2[i, i]) for i in range(5)] == [0, 0, 0, 0, 0]

    # Check g*(c) = -c, g*(s) = s on W = {sum x_i = 0}.
    x = sp.symbols("x:5")
    X = list(x) + [-sum(x)]
    c_poly = sp.expand(
        sum(
            theta.C(i, j) * theta.C(j, k) * theta.C(k, i) * X[i] * X[j] * X[k]
            for i, j, k in combinations(range(6), 3)
        )
    )
    Xg = [X[g[i]] for i in range(6)]
    c_g = sp.expand(
        sum(
            theta.C(i, j) * theta.C(j, k) * theta.C(k, i) * Xg[i] * Xg[j] * Xg[k]
            for i, j, k in combinations(range(6), 3)
        )
    )
    s_poly = sp.expand(sum(z**3 for z in X))
    s_g = sp.expand(sum(z**3 for z in Xg))
    assert sp.expand(c_g + c_poly) == 0
    assert sp.expand(s_g - s_poly) == 0

    # 4. Bridge to C1440 §6.2: mod-5 identity c(x) == det(M_{i+j})_{0<=i,j<=2} (mod 5).
    # Moments M_j = sum_{t=0}^4 X[t] * t^j + (X[5] if j == 4 else 0) on sum X = 0.
    moments = [
        sum(X[t] * (t**j) for t in range(5)) + (X[5] if j == 4 else 0)
        for j in range(5)
    ]
    hankel = sp.Matrix([[moments[i + j] for j in range(3)] for i in range(3)])
    hankel_det = sp.Poly(sp.expand(hankel.det()), *x, modulus=5)
    c_mod5 = sp.Poly(c_poly, *x, modulus=5)
    assert hankel_det == c_mod5

    return {
        "component_group_smith_Q": smith_Q,
        "descent_involution_on_Omega": g,
        "descent_matrix_on_L": [[int(M_g[i, j]) for j in range(5)] for i in range(5)],
        "exact_j_invariant": "488095744/125",
        "g_action_on_c_s": {"c": "-c", "s": "+s"},
        "hankel_mod5_exact_match": True,
        "j_match_mod_5_pow": prec,
        "qE_unit_mod_5_pow_15": qE_unit,
        "qE_valuation_at_5": 3,
        "q_over_lambda_mod_5_pow_15": q_over_lam,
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
