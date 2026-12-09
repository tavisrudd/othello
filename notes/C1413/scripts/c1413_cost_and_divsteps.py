#!/usr/bin/env python3
"""C1413: divstep bounds, half-delta check, and the M/S/I cost model for P-384 signing.

Part A (exact): published iteration bounds at 384 bits and the batch counts they imply;
a full-precision simulation showing that BoringSSL's eta-form divstep with the update
`eta' = (swap ? -eta : eta) - 2` is exactly Wuille's half-delta recurrence, and that a
constant 885-step (15 x 59) / 900-step (15 x 60) half-delta inversion returns the correct
inverse mod p and mod n on a deterministic sample. Bounds themselves are cited, not
re-proved.

Part B (model): abstract field-operation counts for the current BoringSSL CL 107008
fixed-base signing path vs the packet's affine tree, swept over S/M and I/M ratios, and a
crude inference of I/M from the CL's own Apple M5 Pro numbers. Inputs are stated below
with provenance; outputs are model numbers, not measurements.

Usage:  python3 -I c1413_cost_and_divsteps.py OUT.json
        python3 -I c1413_cost_and_divsteps.py --check OUT.json
"""
import json
import sys
from fractions import Fraction
from random import Random

P = 2**384 - 2**128 - 2**96 + 2**32 - 1
N = int("FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFC7634D81F4372DDF581A0DB248B0A77AECEC196ACCC52973", 16)
D = 384

# ------------------------------------------------------------------ Part A
def bounds():
    by_11_2 = (49 * D + 57) // 17 if D >= 46 else (49 * D + 80) // 17  # BY19 Thm 11.2
    wu_std = max(2 * ((2455 * D + 1402) // 1736), 2 * ((2455 * D + 1676) // 1736) - 1)
    wu_hd_hull = (3787 * D + 2166) // 1644      # verified for M <= 2^4096
    wu_hd_proof = (45907 * D + 26313) // 19929  # genproofhd.md, g <= f, all M
    out = {"bits": D, "bernstein_yang_thm_11_2": by_11_2, "wuille_standard_hull": wu_std,
           "wuille_half_delta_hull": wu_hd_hull, "wuille_half_delta_generic_proof": wu_hd_proof,
           "boringssl_cl107008_steps": 19 * 60}
    out["batches"] = {
        f"{name}@{k}": -(-v // k)
        for name, v in (("by_11_2", by_11_2), ("wuille_standard", wu_std), ("half_delta", wu_hd_proof))
        for k in (59, 60, 62)}
    return out


def eta_step(eta, f, g, half_delta):
    """BoringSSL ecp_nistz384_divsteps semantics on full integers (eta = -delta)."""
    negative = eta < 0
    odd = g & 1
    swap = negative and odd
    if odd:
        g = g - f if negative else g + f
    eta = (-eta if swap else eta) - (2 if half_delta else 1)
    if swap:
        f = f + g  # f + (g_old - f) = g_old
    return eta, f, g >> 1


def wuille_step(delta, f, g, half_delta):
    c = 2 if half_delta else 1
    if delta > 0 and g & 1:
        return c - delta, g, (g - f) >> 1
    if g & 1:
        return c + delta, f, (g + f) >> 1
    return c + delta, f, g >> 1


def ct_inverse_hd(x, m, steps):
    """Constant-step half-delta inversion with (d, e) cofactors mod m."""
    delta, f, g, d, e = 1, m, x, 0, 1
    inv2 = (m + 1) // 2
    for _ in range(steps):
        if delta > 0 and g & 1:
            delta, f, g, d, e = 2 - delta, g, (g - f) >> 1, e, (e - d) * inv2 % m
        elif g & 1:
            delta, g, e = 2 + delta, (g + f) >> 1, (e + d) * inv2 % m
        else:
            delta, g, e = 2 + delta, g >> 1, e * inv2 % m
    assert g == 0 and abs(f) == 1
    return d * f % m


def iterations(x, m, half_delta):
    delta, f, g, k = 1, m, x, 0
    while g:
        delta, f, g = wuille_step(delta, f, g, half_delta)
        k += 1
    return k


def divstep_sim():
    rng = Random(1413)
    out = {}
    for name, m in (("p", P), ("n", N)):
        xs = [1, 2, 3, m - 1, m - 2] + [1 << i for i in range(1, 384)] + \
             [rng.randrange(1, m) for _ in range(1500)]
        # eta-form (BoringSSL code shape) == Wuille form, step by step, both variants
        for x in xs[:200]:
            for hd in (False, True):
                eta, f1, g1 = -1, m, x
                delta, f2, g2 = 1, m, x
                for _ in range(64):
                    eta, f1, g1 = eta_step(eta, f1, g1, hd)
                    delta, f2, g2 = wuille_step(delta, f2, g2, hd)
                    assert (eta, f1, g1) == (-delta, f2, g2)
        std = [iterations(x, m, False) for x in xs]
        hd = [iterations(x, m, True) for x in xs]
        for x in xs[::25]:
            for steps in (885, 900):
                assert ct_inverse_hd(x, m, steps) * x % m == 1
        out[name] = {"samples": len(xs), "standard_max": max(std), "half_delta_max": max(hd),
                     "standard_mean_x100": round(100 * sum(std) / len(std)),
                     "half_delta_mean_x100": round(100 * sum(hd) / len(hd)),
                     "eta_form_equivalence_checked_inputs": 200,
                     "ct_inverse_885_and_900_checked_inputs": len(xs[::25])}
    return out


# ------------------------------------------------------------------ Part B
# Provenance of the counts (BoringSSL CL 107008 PS3, commit 8029efa2f43b):
#   ecp_nistz384_point_add_affine: 8 mul_mont + 3 sqr_mont (p384-armv8-asm.pl);
#   ecp_nistz384_point_mul_base: 64 add_affine (loop i = 1..64), 65 select_w6;
#   signing = 1 field inversion (affine x) + 1 scalar inversion (k^-1);
#   field addition-chain fallback: 383 sqr + 13 mul (counted in the C source);
#   scalar addition chain: modelled as 383 S + 60 M (not counted; assumption).
ADD_AFFINE = (8, 3)
CHAIN_F = (13, 383)
CHAIN_N = (60, 383)
M5 = {"keygen_us": Fraction(115, 10), "sign_us": Fraction(165, 10), "sign_chain_us": Fraction(254, 10)}


def baseline(b, s, iota, batch_inversions):
    m, sq = ADD_AFFINE
    arith = 64 * (m + s * sq)
    inv = 2 * (3 + Fraction(iota, b)) if batch_inversions and b > 1 else 2 * iota
    return arith + inv


def packet_tree(b, s, iota):
    # packet: (314 - 21/b) M + 63 S + (7/b) I per signature, plus one scalar inversion
    scalar_inv = (3 + Fraction(iota, b)) if b > 1 else iota
    return (314 - Fraction(21, b)) + 63 * s + Fraction(7 * iota, b) + scalar_inv


def infer_iota(s, eps_keygen):
    """Solve keygen = 64*A*t + I + eps and sign_chain - sign = 2*chain_avg - 2I (M5 Pro)."""
    A = ADD_AFFINE[0] + s * ADD_AFFINE[1]
    chain = (CHAIN_F[0] + s * CHAIN_F[1]) + (CHAIN_N[0] + s * CHAIN_N[1])
    delta = M5["sign_chain_us"] - M5["sign_us"]
    # chain*t - 2*(keygen - eps - 64 A t) = delta
    t = (delta + 2 * (M5["keygen_us"] - eps_keygen)) / (chain + 128 * A)
    I = M5["keygen_us"] - eps_keygen - 64 * A * t
    return t, I


def model():
    out = {"inputs": {"add_affine_MS": ADD_AFFINE, "chain_field_MS": CHAIN_F,
                      "chain_scalar_MS_assumed": CHAIN_N,
                      "m5_pro_us": {k: str(v) for k, v in M5.items()}}}
    inf = []
    for s in (Fraction(7, 10), Fraction(85, 100), Fraction(1)):
        for eps in (Fraction(0), Fraction(1), Fraction(2)):
            t, I = infer_iota(s, eps)
            inf.append({"S_over_M": str(s), "keygen_overhead_us": str(eps),
                        "t_M_ns": round(float(t) * 1000, 2), "I_div_us": round(float(I), 3),
                        "I_over_M": round(float(I / t), 1),
                        "half_delta_saving_pct_of_sign": round(float(2 * I * Fraction(4, 19) / M5["sign_us"]) * 100, 2)})
    out["inferred_inversion_cost"] = inf
    rows = []
    for s in (Fraction(85, 100), Fraction(1)):
        for iota in (40, 55, 75, 100):
            for b in (1, 8, 32):
                base_ser = baseline(b, s, iota, False)
                base_bat = baseline(b, s, iota, True)
                tree = packet_tree(b, s, iota)
                rows.append({"S_over_M": str(s), "I_over_M": iota, "b": b,
                             "boringssl_serial_Meq": round(float(base_ser), 1),
                             "boringssl_plus_batched_inversions_Meq": round(float(base_bat), 1),
                             "packet_affine_tree_Meq": round(float(tree), 1),
                             "speedup_vs_batched_baseline": round(float(base_bat / tree), 3)})
    out["per_signature_Meq"] = rows
    s = Fraction(85, 100)
    m, sq = ADD_AFFINE
    out["b1_breakeven_I_over_M_at_S085"] = round(float(
        (64 * (m + s * sq) - (293 + 63 * s)) / 6), 1)
    return out


def build():
    return {"schema": "c1413-cost-divsteps-v1", "bounds": bounds(),
            "divstep_simulation": divstep_sim(), "cost_model": model()}


def main(argv):
    check = argv[1:2] == ["--check"]
    path = argv[-1]
    text = json.dumps(build(), indent=1, sort_keys=True) + "\n"
    if check:
        with open(path) as fh:
            ok = fh.read() == text
        print("check:", "OK" if ok else "MISMATCH")
        return 0 if ok else 1
    with open(path, "w") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
