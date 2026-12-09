#!/usr/bin/env python3
"""C1413: exceptional-case check of BoringSSL's serial Booth fixed-base schedule.

BoringSSL's nistz fixed-base loop (p256-nistz.cc.inc on main; p384-nistz.cc.inc in
Gerrit CL 107008 patch set 3, commit 8029efa2f43bc51d7723f7f2d01a332376a13c48)
accumulates p += t_i for Booth windows i = 1..W-1 in increasing order, with
t_i = d_i * 2^(w*i) * G read from a table, using point_add_affine, which the source
comments say "does not work if p and t are the same non-infinity point". Infinity
inputs and an inverse pair (result infinity) are handled by the formula/masks.

So the only failure is S_i == T_i (mod n) with T_i != 0 and S_i != 0 (mod n), where
S_i = sum_{j<i} d_j 2^(wj) and T_i = d_i 2^(wi). This script:

  1. emulates booth_recode_w{w}/calc_wvalue bit-exactly and checks sum d_i 2^(wi) = k;
  2. proves by magnitude that windows i with max|S_i - T_i| < n are safe;
  3. for the remaining top windows, enumerates every top-digit tuple and multiplier m,
     solves for k, and keeps those with 0 <= k < n whose Booth digits match: an exact
     list of doubling-case scalars (and inverse-case scalars, which are harmless);
  4. replays every found k through the bit-exact recoding to confirm.

Usage:  python3 -I c1413_booth_schedule_check.py OUT.json
        python3 -I c1413_booth_schedule_check.py --check OUT.json
"""
import json
import sys
from itertools import product

CURVES = {
    "P-384": {"w": 6, "windows": 65, "bits": 384,
              "n": int("FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFC7634D81F4372DDF581A0DB248B0A77AECEC196ACCC52973", 16)},
    "P-256": {"w": 7, "windows": 37, "bits": 256,
              "n": int("FFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551", 16)},
}


def booth_recode(inp, w):
    """Bit-exact Python transcription of booth_recode_w{w} (returns signed digit)."""
    s = inp >> w  # top bit: 0 or 1
    d = ((1 << (w + 1)) - inp - 1) if s else inp
    d = (d >> 1) + (d & 1)
    return -d if s else d


def booth_digits(k, w, windows):
    mask = (1 << (w + 1)) - 1
    out = [booth_recode((k << 1) & mask, w)]
    for i in range(1, windows):
        out.append(booth_recode((k >> (w * i - 1)) & mask, w))
    assert sum(d << (w * i) for i, d in enumerate(out)) == k
    return out


def analyse(name, c):
    w, W, n = c["w"], c["windows"], c["n"]
    half = 1 << (w - 1)
    rec = {"curve": name, "w": w, "windows": W}
    # (1) recoding sanity on boundary scalars
    for k in (0, 1, 2, n - 1, n - 2, (1 << (c["bits"] - 1)), n // 2):
        booth_digits(k, w, W)
    # Digit ranges actually reachable for k < 2^bits (top window is narrow).
    top_bits = c["bits"] - w * (W - 1) + 1  # bits feeding the top window incl. carry
    rec["top_window_input_bits"] = top_bits
    # (2) magnitude: |S_i - T_i| <= half * sum_{j<=i} 2^(wj)
    unsafe_windows = []
    for i in range(1, W):
        bound = half * sum(1 << (w * j) for j in range(i + 1))
        if bound >= n:
            unsafe_windows.append(i)
    rec["windows_not_excluded_by_magnitude"] = unsafe_windows
    # (3) exact enumeration over remaining windows
    doubling, inverse = [], []
    for i in unsafe_windows:
        tail = list(range(i, W))  # digits d_i..d_{W-1} fix T_i and the upper part U
        ranges = [range(-half, half + 1)] * len(tail)
        bound = half * sum(1 << (w * j) for j in range(i + 1))
        mmax = bound // n + 1
        for tup in product(*ranges):
            T = tup[0] << (w * i)
            if T == 0:
                continue
            U = sum(d << (w * j) for d, j in zip(tup[1:], tail[1:]))
            for sign, bucket in ((1, doubling), (-1, inverse)):
                for m in range(-mmax, mmax + 1):
                    # S = sign*T + m*n ; k = S + T + U
                    S = sign * T + m * n
                    if S % n == 0:
                        continue  # p is infinity: handled
                    k = S + T + U
                    if not 0 <= k < n:
                        continue
                    ds = booth_digits(k, w, W)
                    if tuple(ds[i:]) != tup:
                        continue
                    S_real = sum(d << (w * j) for j, d in enumerate(ds[:i]))
                    assert S_real == S
                    bucket.append({"window": i, "k_hex": hex(k), "m": m,
                                   "top_digits": list(tup)})
    key = lambda r: (r["window"], int(r["k_hex"], 16))
    rec["doubling_case_scalars"] = sorted(doubling, key=key)
    rec["inverse_case_scalars_harmless"] = sorted(inverse, key=key)
    rec["serial_schedule_exception_free"] = not doubling
    return rec


def build():
    return {"schema": "c1413-booth-schedule-v1",
            "source": "BoringSSL CL 107008 PS3 8029efa2f43b (P-384); main f4fa657fc07c (P-256)",
            "results": [analyse(k, v) for k, v in CURVES.items()],
            # positive control: a synthetic odd modulus in (2/3, 3/4) * 2^384 must
            # produce a top-window doubling case (k = 2^385 - 2n), proving the
            # enumerator can find one.
            "positive_control": analyse("synthetic n = 11*2^380 + 1",
                                        {"w": 6, "windows": 65, "bits": 384,
                                         "n": 11 * 2**380 + 1})}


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
