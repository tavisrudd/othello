"""Count signed carry and shared marked additions for the two primitive Hecke divisors."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CAPACITY = 4418
ROWS = ((3, 1), (2, -1))
MAX_BITS = 7


def packs(sizes):
    return (sizes + CAPACITY - 1) // CAPACITY


def layers(n, lo, hi):
    """Balanced digits from two rounded quotients, including their possible ties."""
    x = np.abs(n)

    def rounded(k):
        return x if k == 0 else (x + (1 << (k - 1))) >> k

    digit = rounded(lo) - (rounded(hi) << (hi - lo))
    return digit * np.sign(n)


def carry_schedule(n, baseline):
    x = np.abs(n)
    bit_count = int(x.max()).bit_length()
    binary_packs = [int(packs(((x >> j) & 1).sum())) for j in range(bit_count)]
    assert sum(binary_packs) + bit_count == baseline
    # The old binary operation count includes the inversion and subtraction:
    # sum(packs-1) + 2*(bit_count-1) + 2 = sum(packs) + bit_count.
    # At the terminal bit the rounded quotient must be zero.
    end = bit_count + 1
    while not ((x + (1 << (end - 2))) >> (end - 1)).any():
        end -= 1
    choices = {0: (0, [])}
    for hi in range(1, end + 1):
        candidates = []
        for lo in range(max(0, hi - MAX_BITS), hi):
            if lo not in choices:
                continue
            digit = layers(n, lo, hi)
            sizes = np.bincount(np.abs(digit))[1:]
            if not len(sizes):
                continue
            # Add each nonempty bucket to a descending running sum, then add
            # the running sum to the weighted total once per magnitude.
            bucket_cost = int(packs(sizes).sum()) + len(sizes) - 2
            score, windows = choices[lo]
            # Horner contributes one addition at each lower window plus as
            # many doublings as that lower window's width.
            score += bucket_cost + (0 if hi == end else hi - lo + 1)
            candidates.append((score, windows + [(lo, hi)]))
        if candidates:
            choices[hi] = min(candidates)
    cost, windows = choices[end]
    restored = np.zeros_like(n)
    record = []
    for lo, hi in windows:
        d = layers(n, lo, hi)
        assert np.array_equal(layers(-n, lo, hi), -d)
        restored += d << lo
        record.append(
            {"bits": hi - lo, "magnitude_counts": np.bincount(abs(d))[1:].tolist()}
        )
    assert np.array_equal(restored, n)
    assert packed_cost(record) == cost + 2
    return {
        "ordinary_total": cost + 2,
        "old_binary_total": baseline,
        "windows_lsb_first": record,
    }


def packed_cost(windows):
    # Independent count from the operations on formal bucket generators.
    total = 2
    for i, window in enumerate(windows):
        sizes = window["magnitude_counts"]
        labels = np.eye(len(sizes), dtype=int)
        running = np.zeros(len(sizes), dtype=int)
        weighted = running.copy()
        for j in reversed(range(len(sizes))):
            if sizes[j]:
                total += (sizes[j] - 1) // CAPACITY + int(running.any())
                running += labels[j]
            total += int(weighted.any())
            weighted += running
        assert weighted.tolist() == [j + 1 if s else 0 for j, s in enumerate(sizes)]
        if i + 1 < len(windows):
            total += window["bits"] + 1
    return total


def marked_schedule(low):
    flip = (low[:, 0] < 0) | ((low[:, 0] == 0) & (low[:, 1] < 0))
    orientation = np.where(flip, -1, 1)
    types, inverse, sizes = np.unique(
        low * orientation[:, None], axis=0, return_inverse=True, return_counts=True
    )
    inverse = inverse.reshape(-1)
    assert np.array_equal(orientation[:, None] * types[inverse], low)
    used = np.any(types != 0, axis=1)
    types, sizes = types[used], sizes[used]
    assert len(types) == 24
    leaves = packs(sizes)
    build = int(sum(leaves - 1))
    post = []
    solo = []
    for j in range(2):
        v = types[:, j]
        # Select the bucket or its deck transform according to this row.
        classes = [np.sign(v) * (abs(v) == m) for m in (1, 2, 3)]
        running, weighted = classes[2].copy(), classes[2].copy()
        for block in reversed(classes[:2]):
            running += block
            weighted += running
        assert np.array_equal(weighted, v)
        joins = sum(np.count_nonzero(group) - 1 for group in classes)
        post.append(int(joins + 4 + 6))
        bins = np.bincount(abs(low[:, j]))[1:]
        solo.append(int(sum(packs(bins) - 1) + 4 + 6))
    return {
        "bucket_types_and_geometric_degrees": [
            [*map(int, t), int(n)] for t, n in zip(types, sizes, strict=True)
        ],
        "shared_leaves": int(sum(leaves)),
        "shared_build_witnesses": build,
        "row_finishing_witnesses": post,
        "marked_witnesses_both_rows": build + sum(post),
        "separate_absolute_digit_buckets": solo,
    }


def compute(path):
    short = json.loads(
        (HERE / "fricke_seed_toric_miller_short_divisor.json").read_bytes()
    )
    profile_path = (
        HERE.parents[2]
        / "ergodis-private/analysis/miller-grid/target_witness_kernel.json"
    )
    prof = json.loads(profile_path.read_bytes())
    v = np.load(path, allow_pickle=False)
    assert v.dtype.str == "<i8" and list(v.shape) == short["array_shape"]
    assert sha256(v.tobytes()).hexdigest() == short["array_sha256"]
    assert np.all(v % 32 == 0)
    v = (v // 32).reshape(-1, 2)
    assert sha256(v.tobytes()).hexdigest() == prof["primitive_array_sha256"]
    coeff = v @ np.array(ROWS).T
    low = (coeff + 3) % 7 - 3
    carry = (coeff - low) // 7
    assert np.array_equal(low + 7 * carry, coeff)
    old = prof["primitive_schedule"]
    assert [r["basis_row"] for r in old] == [list(r) for r in ROWS]
    return {
        "source_sha256": short["array_sha256"],
        "capacity": CAPACITY,
        "basis_rows": ROWS,
        "max_window_bits": MAX_BITS,
        "carry_rows": [
            carry_schedule(carry[:, j], r["ordinary_total_including_inverse"])
            for j, r in enumerate(old)
        ],
        "marked": marked_schedule(low),
        "prior_marked_totals": [r["evaluated_total_including_bridge"] for r in old],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--array", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    record = compute(args.array)
    raw = (json.dumps(record, indent=2) + "\n").encode()
    path = Path(__file__).with_suffix(".json")
    if args.check:
        assert path.read_bytes() == raw
    else:
        path.write_bytes(raw)
    print("Ordinary operations", [r["ordinary_total"] for r in record["carry_rows"]])
    print("Joint marked witnesses", record["marked"]["marked_witnesses_both_rows"])


if __name__ == "__main__":
    main()
