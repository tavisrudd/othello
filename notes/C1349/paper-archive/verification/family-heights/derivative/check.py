#!/usr/bin/env python3
"""Check the compact derivative summary and its binding to the certificate.

The checks take the recorded intervals and tail bound as inputs.
Recomputing the L-sum, kernel bounds, and analytic tails requires a full replay.
"""

from decimal import Decimal
from fractions import Fraction
from hashlib import sha256
import json
import math
from pathlib import Path
from struct import Struct


FORMAT = b"ergodis.symmetric-power-l.derivatives.v1"
CURVE = [0, 0, 0, -3024, -26136]
CUTOFF = 10**10
HEADER = Struct("<I8sIIIQ32s")
REQUEST = Struct("<8Q5q")
ARM = Struct("<QQd")
KERNEL = Struct("<QQqq32s")
SUM_METADATA = Struct("<4Q32s")
ARM_SUM = Struct("<16s16s32s")
SMOOTHING = Struct("<Q5d")


def check(condition, message):
    if not condition:
        raise SystemExit(message)


def check_certificate(data, local_hash, tail_upper):
    version, marker, body_start, name_size, reserved, body_size, fingerprint = (
        HEADER.unpack_from(data)
    )
    check(
        (version, marker, reserved) == (1, b"ERGDENS\0", 0)
        and name_size == len(FORMAT)
        and body_start == HEADER.size + name_size
        and len(data) == body_start + body_size
        and data[HEADER.size:body_start] == FORMAT,
        "Invalid dense certificate header",
    )
    canonical = "\n".join(
        [
            FORMAT.decode("ascii"),
            f"curve={CURVE}",
            f"local_sha256={local_hash}",
            f"cutoff={CUTOFF}",
            "twice_s=6",
            "smoothings=3ff0000000000000",
            "bits=3",
            "d1=12",
            "derivative_order=2",
            "",
        ]
    )
    check(fingerprint == sha256(canonical.encode("ascii")).digest(), "Request fingerprint differs")

    header = REQUEST.unpack_from(data, body_start)
    check(header == (5, 6, CUTOFF, 3, 12, 3, 3, 3, *CURVE), "Invalid body request")
    arms, smoothings, kernels = header[5:8]
    arm_start = body_start + REQUEST.size
    kernel_start = arm_start + arms * ARM.size
    sum_start = kernel_start + kernels * KERNEL.size
    smoothing_start = sum_start + SUM_METADATA.size + arms * ARM_SUM.size
    check(
        len(data) == smoothing_start + smoothings * SMOOTHING.size,
        "Certificate body size disagrees with the record counts",
    )

    for order in range(arms):
        twice_s, moment, scale = ARM.unpack_from(data, arm_start + order * ARM.size)
        check(
            (twice_s, moment) == (6, order) and math.isfinite(scale) and scale > 0,
            f"Invalid sum arm for order {order}",
        )
    for order in range(kernels):
        twice_s, moment, first, last, _ = KERNEL.unpack_from(
            data, kernel_start + order * KERNEL.size
        )
        check(
            (twice_s, moment) == (6, order) and first <= last,
            f"Invalid kernel extents for order {order}",
        )
    terms, _, _, _, _ = SUM_METADATA.unpack_from(data, sum_start)
    check(terms == CUTOFF, "Term count disagrees with the request")

    for order in range(smoothings):
        k, t0, truncated_lo, truncated_hi, full_lo, full_hi = SMOOTHING.unpack_from(
            data, smoothing_start + order * SMOOTHING.size
        )
        check(
            (k, t0) == (order, 1.0)
            and math.isfinite(full_lo)
            and math.isfinite(full_hi)
            and full_lo <= truncated_lo <= truncated_hi <= full_hi,
            f"Invalid nested enclosures for order {order}",
        )
        full_interval = Fraction(full_lo), Fraction(full_hi)
        if order == 2:
            left_margin = Fraction(truncated_lo) - full_interval[0]
            right_margin = full_interval[1] - Fraction(truncated_hi)
            check(
                0 < tail_upper <= min(left_margin, right_margin),
                "Recorded coefficient tail exceeds a second-derivative expansion margin",
            )
        yield full_interval


def main():
    here = Path(__file__).resolve().parent
    data = (here / "certificate.bin").read_bytes()
    local_hash = sha256((here / "local.txt").read_bytes()).hexdigest()
    summary = json.loads((here / "value.json").read_bytes())
    tail = json.loads((here / "tail.json").read_bytes())

    check(summary["certificate_sha256"] == sha256(data).hexdigest(), "Certificate hash differs")
    check(summary["local_sha256"] == local_hash, "Local input hash differs")
    request_fields = ("curve", "sym_power", "twice_s", "cutoff", "bits", "smoothing")
    check(
        tuple(summary[key] for key in request_fields) == (CURVE, 5, 6, CUTOFF, 3, 1),
        "Unexpected second-fibre request",
    )
    check(
        (tail["cutoff"], tail["order"], tail["t0"]) == (CUTOFF, 2, 1),
        "Tail bound uses a different cutoff, derivative order, or smoothing",
    )
    tail_upper = Fraction(tail["tail_upper"])

    intervals = summary["ordinary_derivatives"]
    check(set(intervals) == {"0", "1", "2"}, "Expected three ordinary derivative intervals")
    for order, (cert_lo, cert_hi) in enumerate(check_certificate(data, local_hash, tail_upper)):
        lo, hi = map(Fraction, intervals[str(order)])
        check(lo <= cert_lo <= cert_hi <= hi, f"Decimal bounds fail to enclose order {order}")

    second_lo, second_hi = map(Fraction, intervals["2"])
    check(second_lo > 0, "The second derivative enclosure must be positive")
    radius = Decimal(summary["second_relative_radius_upper"])
    check(radius.is_finite() and len(radius.as_tuple().digits) == 12, "Invalid radius precision")
    exact_bound = (second_hi - second_lo) / (2 * second_lo)
    quantum = Fraction(10) ** radius.as_tuple().exponent
    check(0 <= Fraction(radius) - exact_bound < quantum, "Inconsistent relative radius bound")

    print("Verified the second-fibre request, recorded intervals, tail margins, and relative radius.")


if __name__ == "__main__":
    main()
