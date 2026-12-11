"""Level 1 upgrade for C1439: exact individual modular forms A(q), B(q), global nonvanishing on smooth locus, and Sp_10(Z) splitting at h^2=-27."""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import combinations
import json
from math import comb, gcd, isqrt
from pathlib import Path
from typing import Any

import sympy as sp

import theta

# Explicit Sp_10(Z) matrix gamma = [[A, B], [C, D]] with entries in {-1, 0, 1}
# sending Omega((-3 + i*sqrt(3))/12) to ((1 + i*sqrt(3))/2) * I_5.
SP10_A = [
    [-1, 1, 0, 0, 1],
    [1, 1, 0, -1, 0],
    [-1, 0, 0, -1, 1],
    [0, 1, -1, 1, 0],
    [0, -1, 0, 1, 1],
]
SP10_B = [
    [-1, 1, 0, 0, 1],
    [0, 0, 0, 0, 0],
    [-1, 0, 0, -1, 1],
    [0, 1, -1, 1, 0],
    [0, 0, 0, 0, 0],
]
SP10_C = [
    [0, 1, -1, -1, 1],
    [0, 0, 1, -1, 1],
    [-1, 1, 1, -1, 0],
    [-1, 1, 0, 1, -1],
    [1, -1, 1, 0, 0],
]
SP10_D = [
    [-1, 1, 0, 0, 1],
    [0, 0, 1, -1, 1],
    [-1, 0, 0, -1, 1],
    [0, 1, -1, 1, 0],
    [1, -1, 1, 0, 0],
]


def mul_series(a: list[int], b: list[int], n: int) -> list[int]:
    return [
        sum(a[j] * b[i - j] for j in range(max(0, i - len(b) + 1), min(i, len(a) - 1) + 1))
        for i in range(n + 1)
    ]


def euler_power(step: int, power: int, n: int) -> list[int]:
    assert power >= 0
    a = [1] + [0] * n
    for k in range(step, n + 1, step):
        b = [0] * (n + 1)
        for j in range(power + 1):
            if j * k <= n:
                b[j * k] = ((-1) ** j) * comb(power, j)
        a = mul_series(a, b, n)
    return a


def theta_a2_series(max_deg: int) -> list[int]:
    """Coefficients of theta_{A_2}(t) = sum_{m,n in Z} t^{m^2 + mn + n^2} through t^{max_deg}."""
    # m^2 + mn + n^2 = (m + n/2)^2 + 3 n^2 / 4 <= max_deg => |n| <= isqrt(4*max_deg//3)
    bound_n = isqrt(4 * max_deg // 3) + 1
    coeffs = [0] * (max_deg + 1)
    for n in range(-bound_n, bound_n + 1):
        rem = 4 * max_deg - 3 * n * n
        if rem < 0:
            continue
        r = isqrt(rem)
        m_min = (-n - r) // 2 - 1
        m_max = (-n + r) // 2 + 1
        for m in range(m_min, m_max + 1):
            val = m * m + m * n + n * n
            if val <= max_deg:
                coeffs[val] += 1
    return coeffs


def verify_eta_quotient_cusps() -> dict[str, Any]:
    """Verify Ono Thms 1.64-1.65 for g(z) = eta(2z)^5 eta(8z)^9 / (eta(z)^2 eta(4z)^2) on Gamma_0(192)."""
    level = 192
    exps = {1: -2, 2: 5, 4: -2, 8: 9}
    assert sum(exps.values()) == 10  # weight 5
    sum_delta = sum(d * r for d, r in exps.items())
    sum_dual = sum((level // d) * r for d, r in exps.items())
    assert sum_delta == 72 and sum_delta % 24 == 0
    assert sum_dual == 216 and sum_dual % 24 == 0
    # Product s = prod d^{r_d} = 2^{28}, a perfect square => character ((-1)^5 * s / d) = (-1 / d)
    two_valuation = sum(r * (d.bit_length() - 1) for d, r in exps.items())
    assert two_valuation == 28 and two_valuation % 2 == 0

    cusp_numerators: dict[str, str] = {}
    min_val: Fraction | None = None
    for c in range(1, level + 1):
        if level % c != 0:
            continue
        val = sum(Fraction(gcd(c, d) ** 2 * r, d) for d, r in exps.items())
        assert val > 0
        cusp_numerators[str(c)] = f"{val.numerator}/{val.denominator}"
        if min_val is None or val < min_val:
            min_val = val
    assert min_val == Fraction(9, 8)
    return {
        "character": "(-1/d)",
        "cusp_order_numerators": cusp_numerators,
        "exponents": {str(k): v for k, v in sorted(exps.items())},
        "level": level,
        "min_cusp_numerator": "9/8",
        "sum_delta_r": sum_delta,
        "sum_dual_r": sum_dual,
        "weight": 5,
    }


def verify_sp10_splitting() -> dict[str, Any]:
    """Symbolically verify gamma in Sp_10(Z) maps Omega((-3+i*sqrt(3))/12) to ((1+i*sqrt(3))/2)*I_5."""
    Q = sp.eye(5) + sp.ones(5, 5)
    D_cyc = sp.Matrix(5, 5, lambda i, j: 1 if (i - j) % 5 in (1, 4) else 0)
    z1 = (-3 + sp.I * sp.sqrt(3)) / 6
    Om = sp.simplify((z1 / 2) * Q + D_cyc / 2)

    A = sp.Matrix(SP10_A)
    B = sp.Matrix(SP10_B)
    C_m = sp.Matrix(SP10_C)
    D_m = sp.Matrix(SP10_D)
    gam = sp.BlockMatrix([[A, B], [C_m, D_m]]).as_explicit()
    J10 = sp.BlockMatrix(
        [[sp.zeros(5, 5), sp.eye(5)], [-sp.eye(5), sp.zeros(5, 5)]]
    ).as_explicit()
    assert gam * J10 * gam.T == J10
    assert gam.det() == 1

    Om_new = sp.expand_complex((A * Om + B) * (C_m * Om + D_m).inv())
    zeta6 = (1 + sp.I * sp.sqrt(3)) / 2
    assert Om_new == zeta6 * sp.eye(5)

    return {
        "A": SP10_A,
        "B": SP10_B,
        "C": SP10_C,
        "D": SP10_D,
        "target_period_matrix": "((1 + i*sqrt(3))/2) * I_5",
        "tau": "(-3 + i*sqrt(3))/12",
    }


def verify_singular_at_h2_minus_27() -> dict[str, Any]:
    """Verify via Groebner basis that X_h: 3c + hs = 0 is singular at h^2 = -27 (all 5 charts)."""
    x = sp.symbols("x:5")
    h = sp.Symbol("h")
    X = list(x) + [-sum(x)]
    c = sp.expand(
        sum(
            theta.C(i, j) * theta.C(j, k) * theta.C(k, i) * X[i] * X[j] * X[k]
            for i, j, k in combinations(range(6), 3)
        )
    )
    S = sp.expand(sum(z**3 for z in X))
    F = 3 * c + h * S
    grad = [sp.diff(F, z) for z in x]
    chart_singular: list[bool] = []
    for j in range(5):
        g = sp.groebner(
            [f.subs(x[j], 1) for f in grad] + [h**2 + 27],
            *[z for i, z in enumerate(x) if i != j],
            h,
            order="grevlex",
        )
        chart_singular.append(list(g) != [1])
    assert all(chart_singular)
    return {
        "equation": "h^2 + 27 = 0",
        "singular_in_all_5_charts": chart_singular,
    }


def compute(theta_data: dict[str, Any] | None = None) -> dict[str, Any]:
    if theta_data is None:
        theta_data = theta.compute()
    N = int(theta_data["N"])
    assert N == 80
    A_full: list[int] = theta_data["A"]
    B_full: list[int] = theta_data["B"]

    # Express in q-series through q^80:
    # A(q) = prod(1 - q^{2n})^9 * theta_{A_2}(q^2)
    # B(q) = -9 * q * prod(1 - q^{2n})^3 * prod(1 - q^{6n})^6 * theta_{A_2}(q^2)
    a2_t = theta_a2_series(N // 2)
    a2_q = [a2_t[k // 2] if k % 2 == 0 else 0 for k in range(N + 1)]

    e2_9 = euler_power(2, 9, N)
    A_pred = mul_series(e2_9, a2_q, N)
    assert A_pred == A_full

    e2_3 = euler_power(2, 3, N)
    e6_6 = euler_power(6, 6, N)
    B_pred_unshifted = mul_series(mul_series(e2_3, e6_6, N), a2_q, N)
    B_pred = [0] + [-9 * u for u in B_pred_unshifted[:-1]]
    assert B_pred == B_full

    # Valence bound for weight 6 on Gamma_0(192) (index 384): 6 * 384 / 12 = 192.
    # First possible nonzero v-exponent in A(z) - G(z) is 3 + 4*(N+1) = 327 > 192.
    weight6_valence_bound = 6 * 384 // 12
    first_possible_v_exp = 3 + 4 * (N + 1)
    assert weight6_valence_bound == 192 and first_possible_v_exp == 327 > weight6_valence_bound

    return {
        "A_formula": "q^{3/4} A(q) = eta(2*tau)^9 * theta_{A_2}(2*tau)",
        "B_formula": "q^{3/4} B(q) = -9 * eta(2*tau)^3 * eta(6*tau)^6 * theta_{A_2}(2*tau)",
        "N": N,
        "eta_quotient_cusps": verify_eta_quotient_cusps(),
        "first_possible_v_exponent": first_possible_v_exp,
        "singular_fibre_at_zero": verify_singular_at_h2_minus_27(),
        "sp10_splitting_at_z1": verify_sp10_splitting(),
        "theta_a2_coeffs_in_q2": a2_t,
        "weight6_valence_bound": weight6_valence_bound,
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
