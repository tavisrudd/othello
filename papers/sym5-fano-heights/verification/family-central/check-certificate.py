"""Read the retained binary64 intervals and verify the printed decimal bounds."""
import hashlib
import struct
from fractions import Fraction as Q
from pathlib import Path

root = Path(__file__).resolve().parent
for line in (root / "BYTES").read_text().splitlines():
    length, name = line.split("  ", 1)
    assert (root / name).stat().st_size == int(length), name
cert = (root / "central-value.cert").read_bytes()
version, magic, header, id_len, reserved, size, source = struct.unpack_from("<I8sIIIQ32s", cert)
format_id = b"ergodis.symmetric-power-l.v1"
assert (version, magic, header, id_len, reserved, size) == (1, b"ERGDENS\0", 96, len(format_id), 0, 544)
assert len(cert) == header + size and cert[64:header] == format_id.ljust(header - 64, b"\0")

m, twice_s, cutoff, bits, d1, arms, smoothings, kernels = struct.unpack_from("<8Q", cert, header)
assert (m, twice_s, cutoff, bits, d1, arms, smoothings, kernels) == (5, 6, 20000000000, 6, 12, 3, 2, 1)
curve = list(struct.unpack_from("<5q", cert, header + 64))
assert curve == [0, 0, 0, -3024, -26136]
local = hashlib.sha256((root / "sym5.local").read_bytes()).hexdigest()
request = (f"{format_id.decode()}\ncurve={curve}\nlocal_sha256={local}\n"
           f"cutoff={cutoff}\ntwice_s={twice_s}\nsmoothings=3ff0000000000000,3ff4000000000000\n"
           f"bits={bits}\nd1={d1}\n")
assert source == hashlib.sha256(request.encode()).digest()

# The request and curve precede the arms (16 bytes each) and the kernel hashes (56 each).
counts = header + 104 + 16 * arms + 56 * kernels
terms, small, large, omega = struct.unpack_from("<4Q", cert, counts)
assert (terms, small, large, omega) == (cutoff, 13132, 882193584, 10)
prefix = (root / "prefix-check.txt").read_text().splitlines()
assert prefix[-1] == "check=pass"
record = next(line for line in prefix if line.startswith("traces_proved="))
prefix_counts = dict(token.split("=") for token in record.split())
assert int(prefix_counts["bad_primes"]) == 3
extension = (root / "trace-extension.txt").read_text().splitlines()
coverage = dict(token.split("=") for token in extension[0].split())
assert extension[-1] == "exit=0" and coverage["range"] == f"1890058240..{cutoff + 1}"
assert coverage["primes"] == coverage["proved"] and coverage["bad"] == "0"
assert int(prefix_counts["traces_proved"]) + int(coverage["proved"]) == small + large - 3

# After the counts and trace hash come two fixed-point sums and a bin hash per arm.
pos = counts + 64 + arms * 64
rows = list(struct.iter_unpack("<5d", cert[pos:]))
assert len(rows) == smoothings and [r[0] for r in rows] == [1, 1.25]
_, trunc_lo, trunc_hi, lo, hi = map(Q, rows[0])
assert -Q("3.3e-11") <= trunc_lo <= 0 <= trunc_hi <= Q("3.3e-11")
assert -Q("4.251303e-10") <= lo <= trunc_lo <= trunc_hi <= hi <= Q("4.251293e-10")
assert max(trunc_lo - lo, hi - trunc_hi) <= Q("3.922e-10")
assert Q(rows[1][3]) <= lo <= hi <= Q(rows[1][4])
old = dict(token.split("=") for token in (root / "merged.txt").read_text().split())
assert Q(old["ordinary"]) < lo and Q(old["wiggle"]) < lo
print(f"u=3/2 m={m} s={twice_s // 2} cutoff={cutoff} good_traces={small + large - 3}")
print(f"truncated=[{float(trunc_lo):.17e}, {float(trunc_hi):.17e}]")
print(f"with_tail=[{float(lo):.17e}, {float(hi):.17e}]")
print("Outward decimal enclosure [-4.251303e-10, 4.251293e-10]. Zero is inside.")
