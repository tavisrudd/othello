#!/usr/bin/env python3
"""Cross-check the direct derivative certificate and its native replay logs.

This independently decodes framing, request identity, counts and endpoints.
Trace proofs and mesh evaluations remain native verifier claims: this script
checks their presence and exact coverage, rather than rerunning arithmetic.
Only reads inputs; stable JSON goes to stdout. Failures exit nonzero.
"""
import argparse
from decimal import Decimal, localcontext
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import re
import struct


FORMAT = "ergodis.symmetric-power-l.derivatives.v1"
CUTOFF = 14_600_000_000
CURVE = (0, 0, 0, -3024, -26136)
NUMBER = r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?"


def require(condition, message):
    if not condition:
        raise ValueError(message)


class Reader:
    def __init__(self, data):
        self.data = data
        self.pos = 0

    def take(self, count):
        require(0 <= count <= len(self.data)-self.pos, "truncated dense certificate")
        value = self.data[self.pos:self.pos+count]
        self.pos += count
        return value

    def integer(self, code="Q"):
        return struct.unpack("<"+code, self.take(8))[0]

    def real(self):
        value = struct.unpack("<d", self.take(8))[0]
        require(math.isfinite(value), "nonfinite certificate number")
        return value


def local_identity(path):
    data = path.read_bytes()
    fields, bad = {}, {}
    for line in data.decode().splitlines():
        if not line.strip():
            continue
        key, value = line.split(maxsplit=1)
        if key == "bad":
            prime, polynomial = value.split(maxsplit=1)
            require(int(prime) not in bad, "duplicate bad prime")
            bad[int(prime)] = tuple(map(int, polynomial.split(",")))
        elif key == "provenance":
            continue
        else:
            require(key not in fields, "duplicate local field")
            fields[key] = value
    require(fields == {"m": "5", "conductor": "317499070821433344",
                       "root_number": "1", "gamma": "-2,-1,-1,0,0,1"},
            "local fixture differs from the requested fibre")
    require(bad == {2: (1,), 3: (1,), 29: (1, -1)}, "bad Euler factors differ")
    return hashlib.sha256(data).hexdigest()


def decode(data, local_sha):
    r = Reader(data)
    prefix = r.take(64)
    version, = struct.unpack_from("<I", prefix)
    header, size, reserved = struct.unpack_from("<III", prefix, 12)
    payload, = struct.unpack_from("<Q", prefix, 24)
    require(version == 1 and prefix[4:12] == b"ERGDENS\0", "wrong dense framing")
    require(reserved == 0 and 0 < size <= 255, "noncanonical header fields")
    require(header == 64 + ((size+7) & ~7), "noncanonical header length")
    require(len(data) == header+payload, "payload length or trailing bytes differ")
    require(r.take(size) == FORMAT.encode(), "wrong certificate format")
    require(not any(r.take(header-64-size)), "nonzero header padding")
    canonical = (f"{FORMAT}\ncurve={list(CURVE)}\nlocal_sha256={local_sha}\n"
                 f"cutoff={CUTOFF}\ntwice_s=6\nsmoothings=3ff0000000000000\n"
                 "bits=3\nd1=12\nderivative_order=2\n")
    source = hashlib.sha256(canonical.encode()).digest()
    require(prefix[32:64] == source, "request fingerprint mismatch")
    m, twice_s, cutoff, bits, d1, arms, smoothings, meshes = [r.integer() for _ in range(8)]
    require((m, twice_s, cutoff, bits, d1) == (5, 6, CUTOFF, 3, 12),
            "dense request fields differ")
    require((arms, smoothings, meshes) == (3, 3, 3), "unexpected central moment layout")
    require(tuple(r.integer("q") for _ in range(5)) == CURVE, "curve mismatch")
    arm_records = []
    for moment in range(3):
        ts, j, scale = r.integer(), r.integer(), r.real()
        require((ts, j) == (6, moment) and scale > 0, "invalid moment arm")
        arm_records.append((ts, j, scale))
    require(len({x[2] for x in arm_records}) == 1, "central arm scales differ")
    expected_samples, mesh_records = 0, []
    for moment in range(3):
        ts, j, e0, e1 = r.integer(), r.integer(), r.integer("q"), r.integer("q")
        mesh_hash = r.take(32).hex()
        require((ts, j) == (6, moment) and -1074 <= e0 < e1 <= 1024,
                "invalid moment mesh")
        cells = (e1-e0) << bits
        step = max(cells//64, 1)
        expected_samples += (cells+step-1)//step
        mesh_records.append(dict(moment=j, e0=e0, e1=e1, sha256=mesh_hash))
    terms, small, large, omega = [r.integer() for _ in range(4)]
    trace_hash = r.take(32).hex()
    require(terms == CUTOFF, "dense summation coverage is not exactly the cutoff")
    require(0 < small < large < CUTOFF and 0 < omega < 64, "invalid dense counts")
    for _ in range(arms):
        r.take(32)  # Signed i128 total and smooth-part fixed-point accumulators.
        r.take(32)  # SHA-256 of the arm's coefficient bins.
    endpoints = {}
    for expected_order in range(3):
        order, smoothing = r.integer(), r.real()
        truncated = (r.real(), r.real())
        full = (r.real(), r.real())
        require(order == expected_order and smoothing == 1.0, "invalid derivative record")
        require(truncated[0] <= truncated[1] and full[0] <= full[1], "reversed interval")
        require(full[0] <= truncated[0] <= truncated[1] <= full[1], "tail interval shrank")
        endpoints[order] = dict(truncated=truncated, full=full)
    require(r.pos == len(data), "unparsed dense bytes")
    return dict(source_sha256=source.hex(), canonical_request=canonical,
                terms=terms, small_primes=small, large_primes=large, omega_max=omega,
                expected_good_traces=small+large-3, expected_mesh_samples=expected_samples,
                large_trace_sha256=trace_hash, meshes=mesh_records, endpoints=endpoints)


def unique(text, pattern, description):
    found = re.findall(pattern, text, flags=re.MULTILINE)
    require(len(found) == 1, f"expected exactly one {description}")
    return found[0]


def printed_rows(text, dense):
    pattern = (rf"^derivative order=(\d+) t0=({NUMBER}) "
               rf"L=\[({NUMBER}),({NUMBER})\]$")
    rows = re.findall(pattern, text, flags=re.MULTILINE)
    require(len(rows) == 3, "expected exactly three native full endpoint rows")
    result = {}
    for raw_order, smoothing, lo, hi in rows:
        order = int(raw_order)
        require(order in dense and order not in result and Fraction(smoothing) == 1,
                "duplicate or unexpected printed derivative row")
        lower, upper = dense[order]["full"]
        expected = (lower if lower == 0 else math.nextafter(lower, -math.inf),
                    upper if upper == 0 else math.nextafter(upper, math.inf))
        require((float(lo), float(hi)) == expected, "native endpoints disagree with dense bounds")
        require(Fraction(lo) <= Fraction.from_float(lower) and
                Fraction(hi) >= Fraction.from_float(upper), "decimal endpoint is not outward")
        result[order] = (lo, hi)
    return result


def run(args):
    data = args.certificate.read_bytes()
    value, check = args.value.read_text(), args.check.read_text()
    local_sha = local_identity(args.local)
    dense = decode(data, local_sha)
    sha = hashlib.sha256(data).hexdigest()
    header = unique(value, r"^m=(\d+) twice_s=(\d+) cutoff=(\d+) terms=(\d+) "
                    r"small_primes=(\d+) large_primes=(\d+) omega_max=(\d+)$", "value summary")
    require(tuple(map(int, header)) == (5, 6, CUTOFF, dense['terms'], dense['small_primes'],
                                       dense['large_primes'], dense['omega_max']),
            "value counts disagree with dense certificate")
    certificate = unique(value, r"^certificate=(.+) bytes=(\d+) sha256=([0-9a-f]{64})$",
                         "certificate receipt")
    require((int(certificate[1]), certificate[2]) == (len(data), sha), "certificate receipt mismatch")
    require(unique(value, r"^large_trace_sha256=([0-9a-f]{64})$", "large trace hash") ==
            dense['large_trace_sha256'], "trace stream hash mismatch")
    for literal in ("framing=ok source=ok", "replay=identical", "check=pass"):
        require(check.splitlines().count(literal) == 1, f"missing or repeated native {literal}")
    require(check.rstrip().endswith("check=pass"), "native check did not finish successfully")
    samples = int(unique(check, r"^mesh_samples=(\d+) within_bounds=ok$", "mesh check"))
    require(samples == dense['expected_mesh_samples'], "mesh sample coverage mismatch")
    proved, bad = unique(check, rf"^traces_proved=(\d+) bad_primes=(\d+)"
                        rf"(?: seconds={NUMBER})?$", "trace verification")
    require(int(bad) == 3 and int(proved) == dense['expected_good_traces'],
            "proved good-prime count differs from dense coverage minus three bad primes")
    value_rows = printed_rows(value, dense['endpoints'])
    check_rows = printed_rows(check, dense['endpoints'])
    require(value_rows == check_rows, "value and check endpoint text differ")
    second = value_rows[2]
    width = Fraction(second[1])-Fraction(second[0])
    require(Fraction(second[0]) > 0 or Fraction(second[1]) < 0, "L'' interval contains zero")
    require(0 < width < Fraction(1, 10000), "L'' full width is not below 1e-4")
    intervals = {}
    with localcontext() as context:
        context.prec = 2000
        for order, item in dense['endpoints'].items():
            intervals[str(order)] = {
                'dense_full_exact_decimal': [str(Decimal.from_float(x)) for x in item['full']],
                'dense_truncated_exact_decimal': [str(Decimal.from_float(x)) for x in item['truncated']],
                'native_outward_full_decimal': list(value_rows[order]),
            }
        width_decimal = str(Decimal(width.numerator)/Decimal(width.denominator))
    return dict(schema=1, status='pass', format=FORMAT, cutoff=CUTOFF,
                certificate_sha256=sha, certificate_bytes=len(data), local_sha256=local_sha,
                source_sha256=dense['source_sha256'], canonical_request=dense['canonical_request'],
                terms=dense['terms'], small_primes=dense['small_primes'],
                large_primes=dense['large_primes'], good_traces_proved=int(proved), bad_primes=int(bad),
                mesh_samples=samples, large_trace_sha256=dense['large_trace_sha256'],
                meshes=dense['meshes'], ordinary_derivatives=intervals,
                second_full_width_exact_decimal=width_decimal,
                second_full_width_exact_fraction=f'{width.numerator}/{width.denominator}',
                nonzero=True, full_width_below_1e_4=True,
                native_replay_claim='identical', native_mesh_claim='within_bounds',
                native_trace_claim='all_good_primes_proved')


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    for flag, name in [('certificate', 'direct.cert'), ('value', 'value_native.txt'),
                       ('check', 'check_native.txt'), ('local', 'sym5.local')]:
        parser.add_argument('--'+flag, type=Path, default=here/name)
    args = parser.parse_args()
    try:
        result = run(args)
    except (ValueError, OSError, UnicodeError, struct.error, OverflowError) as error:
        parser.exit(1, f'check-direct: {error}\n')
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
