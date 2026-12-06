#!/usr/bin/env python3
"""Exact check: does the 11-adic wall mean c (= 496/45 in the paper) cancel from H and R?

Formulas taken from papers/sym5-fano-heights:
  green.tex      a_ij = -r_ij/7680; the f-frame real entry equals the Green height g_ij in
                 the family frame F plus log|lambda_ij|/7680 (Table tab:frame-corrections).
  thm:finite-matrix  H = a + log(11) * diag(c_AA, c_BB) with off-diagonal c_AB.
  diagonal-frame-proof.tex (end of prop:diagonal-target-scalars proof)
                 v11(lambda_AA) = 0 - 7680*c_AA,
                 v11(lambda_BB) = -7680*(82080/243) - 7680*c_BB,
                 where the first terms are the F-frame means from prop:diagonal-haar and
                 prop:diagonal-relative-profiles and c_ii is the f-frame mean (prop:eleven-mean).
                 v3(lambda_BB) = 4423680, all other orders 0.
  prop:mixed-correction / lem:mixed-target-order
                 v11(lambda_AB) = m/16 (identity-vertex normalization, no mean of f_AB).
Linear forms are dicts over the basis {g_AA, g_AB, g_BB, log3, log11, cAA, cAB, cBB}.
"""
from fractions import Fraction as Fr
from decimal import Decimal as D, getcontext

def add(*fs):
    out = {}
    for f in fs:
        for k, v in f.items():
            out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v != 0}

def scale(s, f):
    return {k: s * v for k, v in f.items()}

L3, L11 = {"log3": Fr(1)}, {"log11": Fr(1)}
m = 32 * 3840 * 144
lam = {  # log|lambda_ij| as linear forms
    "AA": scale(Fr(-7680), {"cAA": Fr(1)}),
    "AB": scale(Fr(m, 16), L11),
    "BB": add(scale(Fr(4423680), L3),
              scale(Fr(-7680) * Fr(82080, 243), L11),
              {"log11cBB": Fr(-7680)}),
}
# represent c_ij*log11 by the single symbol log11c_ij
lam["AA"] = {"log11cAA": Fr(-7680)}
H = {}
for ij in ("AA", "AB", "BB"):
    a = add({"g" + ij: Fr(1)}, scale(Fr(1, 7680), lam[ij]))          # f-frame real entry
    H[ij] = add(a, {"log11c" + ij: Fr(1)})                            # + finite mean term
for ij in ("AA", "AB", "BB"):
    print(ij, "H =", {k: str(v) for k, v in sorted(H[ij].items())})
assert "log11cAA" not in H["AA"] and "log11cBB" not in H["BB"]
assert H["AB"].get("log11cAB") == 1
assert H["BB"] == {"gBB": 1, "log3": 576, "log11": Fr(-82080, 243)}
assert Fr(4423680, 7680) == 576 and Fr(m, 16 * 7680) == 144
assert 7680 * (Fr(82080, 243) + Fr(496, 45)) == 2678784
print("exact: c_AA and c_BB cancel identically; c_AB survives with coefficient 1")

# Numerical sanity on the printed entries of prop:green-heights (20 digits).
getcontext().prec = 40
l3, l11 = D(3).ln(), D(11).ln()
aBB, HBB = D("-1144.5797288761051"), D("-1118.1495943137053")
aAA, aAB = D("-115676.1410483248211"), D("-959.7612197231000")
c = D(496) / D(45)
print("H_BB - a_BB - (496/45)log11 =", f"{HBB - aBB - c * l11:.3e}")
gBB = aBB - (D(4423680) * l3 - D(2678784) * l11) / D(7680)
for cprime in (c, D(0), D(1)):
    a_shift = gBB + (D(4423680) * l3 - D(7680) * (D(82080) / D(243) + cprime) * l11) / D(7680)
    Hb = a_shift + cprime * l11
    R = aAA * Hb - aAB * aAB
    print(f"c_BB={cprime:.6f}: H_BB={Hb:.13f}  R={R:.10f}")
