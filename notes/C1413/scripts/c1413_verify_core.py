#!/usr/bin/env python3
"""C1413: independent re-verification of the P-384 signed-odd order certificate.

Written from the packet's statements, not from its code. Standard library only.
Methods deliberately differ from the packet's (both of which scan digits low to high):

  * representation count of n in D0^W by a TOP-DOWN remainder recursion with an exact
    magnitude cut (|remainder below place i| <= B^i - 1);
  * Theorem 2 (root-partition criterion) and Theorem 1 (proper-subtree safety) checked by
    brute force over every nonce and every partition/subtree pair on toy parameters;
  * the natural-order counterexample checked both as an integer congruence and on the
    curve with an own Jacobian implementation (H = R = 0 at the root addition).

Usage:  python3 -I c1413_verify_core.py OUT.json      (writes canonical JSON)
        python3 -I c1413_verify_core.py --check OUT.json  (regenerate and compare bytes)
"""
import json
import sys
from functools import lru_cache
from random import Random

P = 2**384 - 2**128 - 2**96 + 2**32 - 1
N = int("FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFC7634D81F4372DDF581A0DB248B0A77AECEC196ACCC52973", 16)
B_COEF = int("B3312FA7E23EE7E4988E056BE3F82D19181D9C6EFE8141120314088F5013875AC656398D8A2ED19D2A85C8EDD3EC2AEF", 16)
GX = int("AA87CA22BE8B05378EB1C71EF320AD746E1D3B628BA79B9859F741E082542A385502F25DBF55296C3A545E3872760AB7", 16)
GY = int("3617DE4A96262C6F5D9E98BF9292DC29F8F41DBD289A147CE9DA3113B5F0B8C00A60B1CE1D7E819D7A431D7C90EA0E5F", 16)
COUNTEREXAMPLE_PACKET = int("f80000000000000000000000000000000000000000000000389cb27e0bc8d220a7e5f24db74f58851313e695333ad68d", 16)


# ---------------------------------------------------------------- representations
def rep_counts_topdown(n, B, W, digits0):
    """{hamming_weight: count} of d in digits0^W with sum d_i B^i = n (top-down)."""
    dmax = max(abs(d) for d in digits0)

    @lru_cache(maxsize=None)
    def go(rem, i):  # represent rem with places 0..i-1
        if i == 0:
            return ((0, 1),) if rem == 0 else ()
        place = B ** (i - 1)
        lim_below = dmax * (place - 1) // (B - 1)  # max |sum| of places 0..i-2
        out = {}
        for d in digits0:
            r2 = rem - d * place
            if abs(r2) <= lim_below:
                for w, c in go(r2, i - 1):
                    key = w + (d != 0)
                    out[key] = out.get(key, 0) + c
        return tuple(sorted(out.items()))

    res = dict(go(n, W))
    go.cache_clear()
    return res


def unique_rep(n, B, W, digits0):
    """The digit vector (low to high) of n when unique; else None."""
    dmax = max(abs(d) for d in digits0)
    sols = []

    def walk(rem, i, acc):
        if len(sols) > 1:
            return
        if i == 0:
            if rem == 0:
                sols.append(list(reversed(acc)))
            return
        place = B ** (i - 1)
        lim_below = dmax * (place - 1) // (B - 1)
        for d in digits0:
            r2 = rem - d * place
            if abs(r2) <= lim_below:
                walk(r2, i - 1, acc + [d])

    walk(n, W, [])
    return sols[0] if len(sols) == 1 else None


def recode_signed_odd(k, B, W):
    """Unique all-nonzero signed-odd radix-B digits of odd k, |k| < B^W (low to high)."""
    assert k % 2 == 1 and abs(k) < B**W
    out, r = [], k
    for i in range(W):
        # choose the odd digit d in [-(B-1), B-1] with (r - d) divisible by B and
        # the quotient (r - d)/B odd (the last digit absorbs the remainder): the
        # signed-odd recoding as a remainder walk, not via a = (k+B^W-1)/2.
        d = r if i == W - 1 else r % (2 * B) - B
        assert d % 2 == 1 and abs(d) < B, "remainder out of range"
        out.append(d)
        r = (r - d) // B
    assert r == 0, "k out of range for W windows"
    assert sum(d * B**i for i, d in enumerate(out)) == k
    return out


# ---------------------------------------------------------------- toy brute force
def subset_sum(ds, S, B):
    return sum(ds[i] * B**i for i in S)


def toy_check(n, B, W):
    """Brute-force Theorems 1 and 2 for toy (n,B,W); returns a record."""
    D = [d for d in range(-(B - 1), B, 2)]
    D0 = sorted(D + [0])
    e = unique_rep(n, B, W, D0)
    rec = {"n": n, "B": B, "W": W}
    counts = rep_counts_topdown(n, B, W, D0)
    rec["order_rep_counts"] = {str(k): v for k, v in sorted(counts.items())}
    rec["unique_full_support"] = counts == {W: 1}
    if not rec["unique_full_support"]:
        return rec
    nonces = [k for k in range(1, n, 2)] + [n - k for k in range(2, n, 2)]  # k' for every k
    reps = {k: recode_signed_odd(k, B, W) for k in set(nonces)}
    idx = list(range(W))
    # Theorem 1: every disjoint nonempty A, C with A u C proper.
    t1_viol = 0
    for mask_a in range(1, 2**W):
        for mask_c in range(1, 2**W):
            if mask_a & mask_c or (mask_a | mask_c) == 2**W - 1:
                continue
            A = [i for i in idx if mask_a >> i & 1]
            C = [i for i in idx if mask_c >> i & 1]
            for ds in reps.values():
                a, c = subset_sum(ds, A, B), subset_sum(ds, C, B)
                if a % n == 0 or c % n == 0 or (a - c) % n == 0 or (a + c) % n == 0:
                    t1_viol += 1
    rec["theorem1_violations"] = t1_viol
    # Theorem 2: unordered partitions {A, C}, A = side without top index.
    brute_safe, pred_safe, mismatches = 0, 0, 0
    for mask_a in range(1, 2 ** (W - 1)):
        A = [i for i in idx if mask_a >> i & 1]
        C = [i for i in idx if not mask_a >> i & 1]
        safe = all((subset_sum(ds, A, B) - subset_sum(ds, C, B)) % n != 0 for ds in reps.values())
        n_a = subset_sum(e, A, B)
        pred = (n_a < 0) != (n - n_a < 0)
        brute_safe += safe
        pred_safe += pred
        mismatches += safe != pred
    rec["theorem2_brute_safe"] = brute_safe
    rec["theorem2_predicted_safe"] = pred_safe
    rec["theorem2_mismatches"] = mismatches
    rec["formula_sum_2^i_over_negative_order_digits"] = sum(2**i for i, d in enumerate(e) if d < 0)
    return rec


# ---------------------------------------------------------------- curve arithmetic
def jac_add(p1, p2):
    """General Jacobian addition on y^2 = x^3 - 3x + b (complete via case split)."""
    if p1[2] == 0:
        return p2
    if p2[2] == 0:
        return p1
    x1, y1, z1 = p1
    x2, y2, z2 = p2
    z1s, z2s = z1 * z1 % P, z2 * z2 % P
    u1, u2 = x1 * z2s % P, x2 * z1s % P
    s1, s2 = y1 * z2 * z2s % P, y2 * z1 * z1s % P
    h, r = (u2 - u1) % P, (s2 - s1) % P
    if h == 0:
        return jac_dbl(p1) if r == 0 else (1, 1, 0)
    hh = h * h % P
    hhh = h * hh % P
    v = u1 * hh % P
    x3 = (r * r - hhh - 2 * v) % P
    y3 = (r * (v - x3) - s1 * hhh) % P
    return x3, y3, h * z1 * z2 % P


def jac_dbl(p1):
    x, y, z = p1
    if z == 0 or y == 0:
        return (1, 1, 0)
    zz = z * z % P
    m = 3 * (x - zz) * (x + zz) % P
    s = 4 * x * y * y % P
    x3 = (m * m - 2 * s) % P
    y3 = (m * (s - x3) - 8 * pow(y, 4, P)) % P
    return x3, y3, 2 * y * z % P


def mul(k, pt):
    acc = (1, 1, 0)
    for bit in bin(k)[2:]:
        acc = jac_dbl(acc)
        if bit == "1":
            acc = jac_add(acc, pt)
    return acc


def affine(pt):
    if pt[2] == 0:
        return None
    zi = pow(pt[2], -1, P)
    return pt[0] * zi * zi % P, pt[1] * zi * zi * zi % P


def hr_of(p1, p2):
    x1, y1, z1 = p1
    x2, y2, z2 = p2
    z1s, z2s = z1 * z1 % P, z2 * z2 % P
    return (x2 * z1s - x1 * z2s) % P, (y2 * z1 * z1s - y1 * z2 * z2s) % P


# ---------------------------------------------------------------- main
def build():
    B, W = 64, 64
    D = list(range(-63, 64, 2))
    D0 = sorted(D + [0])
    out = {"schema": "c1413-verify-core-v1"}
    assert (GY * GY - GX**3 + 3 * GX - B_COEF) % P == 0, "G not on curve"
    G = (GX, GY, 1)
    assert mul(N, G)[2] == 0 and mul(N - 1, G)[2] != 0
    out["G_on_curve_and_nG_is_identity"] = True

    counts = rep_counts_topdown(N, B, W, D0)
    out["order_rep_counts_by_weight_topdown"] = {str(k): v for k, v in sorted(counts.items())}
    e = unique_rep(N, B, W, D0)
    assert e is not None and sum(d * B**i for i, d in enumerate(e)) == N
    out["order_digits_low_to_high"] = e
    out["order_support"] = sum(1 for d in e if d)
    neg = [i for i, d in enumerate(e) if d < 0]
    out["negative_digit_indices"] = neg
    out["largest_negative_index"] = max(neg)
    out["top_digit"] = e[-1]
    out["safe_unordered_root_partitions"] = sum(2**i for i in neg)
    # magnitude premise of Theorem 1: |F(d)| <= B^W - 1 < 2n
    out["premise_BW_minus_1_lt_2n"] = B**W - 1 < 2 * N
    # minimum safe depth: side A (without index 63) must lie in {0..max neg}; |A|<=30.
    a_max = max(neg) + 1
    depth_lb = 1 + max((x - 1).bit_length() for x in (a_max, W - a_max))
    out["min_safe_depth"] = {"max_size_of_side_without_top": a_max, "depth_of_best_split": depth_lb,
                             "depth6_needs_32_32_split_feasible": 32 <= a_max}
    # signed-odd recoding round trip on boundary + deterministic sample
    rng = Random(1413)
    ks = [1, 3, N - 2, N - 4] + [rng.randrange(1, N) for _ in range(2000)]
    for k in ks:
        kp = k if k & 1 else N - k
        ds = recode_signed_odd(kp, B, W)
        assert all(d in D for d in ds)
        # agree with the packet's closed form a = (k'+B^W-1)/2
        a = (kp + B**W - 1) // 2
        assert ds == [2 * (a // B**i % B) - (B - 1) for i in range(W)]
    out["recoding_roundtrip_samples"] = len(ks)
    # counterexample for natural order: root = windows {0..62} + window {63}
    ce = 2 * e[-1] * B ** (W - 1) - N
    out["counterexample_recomputed_hex"] = hex(ce)
    out["counterexample_matches_packet"] = ce == COUNTEREXAMPLE_PACKET
    ds = recode_signed_odd(ce, B, W)
    assert 0 < ce < N and ce % 2 == 1
    out["counterexample_digits_are_minus_e_below_63_and_e63_at_63"] = (
        ds[:-1] == [-d for d in e[:-1]] and ds[-1] == e[-1])
    s_a, s_c = subset_sum(ds, range(W - 1), B), ds[-1] * B ** (W - 1)
    out["counterexample_sA_minus_sC_over_n"] = (s_a - s_c) // N if (s_a - s_c) % N == 0 else None
    pa, pc = mul(s_a % N, G), mul(s_c % N, G)
    h, r = hr_of(pa, pc)
    out["counterexample_on_curve_root_H_R_zero"] = (h == 0 and r == 0 and pa[2] != 0)
    # the published safe 30/34 split: A = {0..29}
    n_a = subset_sum(e, range(30), B)
    out["split_30_34_nA_negative"] = n_a < 0
    # toy brute-force validation of Theorems 1 and 2
    toys = []
    toy_census = {}
    for (tb, tw) in ((4, 5), (8, 3), (4, 6)):
        # every odd n in (B^W/2, B^W) with a unique full-support representation;
        # brute-force the 4 with the most predicted safe partitions (nontrivial cases)
        dig0 = sorted(list(range(-(tb - 1), tb, 2)) + [0])
        uniq = []
        for m in range(tb**tw // 2 + 1, tb**tw, 2):
            if rep_counts_topdown(m, tb, tw, dig0) == {tw: 1}:
                em = unique_rep(m, tb, tw, dig0)
                uniq.append((sum(2**i for i, d in enumerate(em) if d < 0), m))
        toy_census[f"B{tb}_W{tw}"] = {"odd_n_in_range": (tb**tw - tb**tw // 2) // 2,
                                      "unique_full_support": len(uniq)}
        # pick n spanning the range of predicted safe counts: min, two middle, max
        uniq.sort()
        picks = sorted({uniq[0], uniq[len(uniq) // 3], uniq[2 * len(uniq) // 3], uniq[-1]})
        for _, m in picks:
            toys.append(toy_check(m, tb, tw))
    out["toy_unique_full_support_census"] = toy_census
    out["toy_brute_force"] = toys
    out["toy_all_theorem1_violations_zero"] = all(t["theorem1_violations"] == 0 for t in toys)
    out["toy_all_theorem2_mismatches_zero"] = all(t["theorem2_mismatches"] == 0 for t in toys)
    out["toy_formula_matches_brute"] = all(
        t["formula_sum_2^i_over_negative_order_digits"] == t["theorem2_brute_safe"] for t in toys)
    return out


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
