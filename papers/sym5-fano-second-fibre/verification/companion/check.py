"""Check the single imaginary companion and the derivative given a central zero."""
from fractions import Fraction as Q
from hashlib import sha256
from math import comb, factorial, prod
from pathlib import Path
import json
import runpy
import struct
import sys

HERE = Path(__file__).resolve().parent
M = 990_000_000
N = 2**12 * 3**10 * 29**5
CURVE = [0, 0, 0, -756, 3267]
# The native request includes the original local file's provenance line.
LOCAL_DIGEST = "4083b01160132ed5dec34d630d9d2c3bb12e6fb168f76c9bfe0fabc4e33c56e6"
INPUTS = ("twist.cert", "twist.txt", "twist.local", "../analytic/refine.py",
          "../analytic/direct.cert", "../periods/comparison.json")
FILES = INPUTS + ("README.md", "check.py", "bounds.json")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def manifest():
    """Check the same named files, in the same order, including the byte counts."""
    lengths, hashes = [], []
    for name in FILES + ("BYTES",):
        path = HERE / name
        require(not path.is_symlink() and path.resolve().is_relative_to(HERE.parent),
                "invalid file path")
        data = path.read_bytes()
        if name != "BYTES":
            lengths.append(f"{len(data)}  {name}\n")
        hashes.append(f"{sha256(data).hexdigest()}  {name}\n")
    require((HERE / "BYTES").read_bytes() == "".join(lengths).encode(), "sizes")
    require((HERE / "SHA256SUMS").read_bytes() == "".join(hashes).encode(), "hashes")


def companion():
    """Read the scalar certificate. The stored weighted sum is an imported input."""
    local = (HERE / "twist.local").read_text().splitlines()
    require(local[:-1] == ["m 5", f"conductor {N}", "root_number 1",
                           "gamma -2,-1,-1,0,0,1", "bad 2 1", "bad 3 1", "bad 29 1,1"]
            and local[-1].startswith("provenance "), "local parameters")
    require(CURVE[3] * 2**4 == -3024 * (-2)**2 and
            CURVE[4] * 2**6 == -26136 * (-2)**3, "elliptic twist")
    require(pow(-2, 14, 29) == 28 and pow(-2, 44, 89) == 1, "quadratic symbols")
    data = (HERE / "twist.cert").read_bytes()
    fields = (HERE / "twist.txt").read_text().splitlines()
    fmt = "ergodis.symmetric-power-l.v1"
    request = (f"{fmt}\ncurve={CURVE}\nlocal_sha256={LOCAL_DIGEST}\ncutoff={M}\n"
               "twice_s=6\nsmoothings=3ff0000000000000\nbits=3\nd1=12\n")
    require(len(data) == 440 and struct.unpack_from("<I8sIIIQ32s", data) ==
            (1, b"ERGDENS\0", 96, len(fmt), 0, 344, sha256(request.encode()).digest())
            and data[64:96] == fmt.encode().ljust(32, b"\0"), "scalar framing or request")
    require(struct.unpack_from("<8Q5q", data, 96) ==
            (5, 6, M, 3, 12, 1, 1, 1, *CURVE), "curve and arm counts")
    twice_s, scale, mesh_s, e0, e1 = struct.unpack_from("<QdQqq", data, 200)
    require((twice_s, mesh_s, e0, e1) == (6, 6, -27, 4) and scale > 0 and
            abs(Q(scale)**2 * N - 1) < Q(1, 2**50), "scale or mesh")
    # The mesh digest, two accumulators and bin digest are pinned as bytes.
    terms, small, large, omega = struct.unpack_from("<4Q", data, 272)
    require((terms, small, large, omega) == (M, 3385, 50361324, 9), "term counts")
    require(fields[0] == f"m=5 twice_s=6 cutoff={M} terms={M} small_primes={small} "
            f"large_primes={large} omega_max={omega}" and
            fields[4] == "large_trace_sha256=" + data[304:336].hex() and
            fields[5] == f"certificate= bytes=440 sha256={sha256(data).hexdigest()}",
            "scalar receipt")
    t, lo, hi, full_lo, full_hi = map(Q, struct.unpack_from("<5d", data, 400))
    require(t == 1 and Q("0.5050574") < full_lo <= lo <= hi <= full_hi < Q("0.505419"),
            "scalar interval")
    require(Q("0.50523797") < lo <= hi < Q("0.50523798"), "truncated interval")
    # Partial summation for the two arms at sigma = 12, with log M < 21.
    require(sum(Q(21**i, factorial(i)) for i in range(36)) > M, "logarithm bound")
    ratio = Q(prod(factorial(k) for k in [12, 13, 14]), 2**37) / Q("3.14")**36
    a = Q(25, 2)
    poly = sum(Q(comb(5, j) * 21**i, factorial(i)) / (a-1)**(j-i+1)
               for j in range(6) for i in range(j+1))
    tail = Q("0.000264")
    require((2 * ratio * N**6 * a * poly)**2 < tail**2 * M**23, "two-arm tail")
    require(lo - tail > Q("0.50497"), "positive twist")
    return {"cutoff": M, "conductor": N, "good_prime_count": small + large - 3,
            "lower_bound": "0.50497", "tail_upper_bound": "0.000264",
            "truncated_interval": ["0.50523797", "0.50523798"]}


def given_zero():
    """Use the ordinary derivative identity with the exact value L(3) = 0."""
    r = runpy.run_path(str(HERE.parent / "analytic/refine.py"))
    cutoff = 14_600_000_000
    rows = r["records"](r["read"]("direct.cert"), cutoff, True)
    c, d = r["coefficient_bounds"]()
    scalar = Q("3.45e-11")
    moment = Q("9.453e-10")
    require(max(map(abs, rows[0][:2])) < scalar, "finite scalar sum")
    require(0 < c < d < 235 and r["moment_tail"](cutoff) < moment, "derivative bounds")
    radius = 235 * scalar + moment
    lo, hi = rows[2][0] - radius, rows[2][1] + radius
    interval = ["19.92975911145", "19.92975914633"]
    require(Q(interval[0]) < lo < hi < Q(interval[1]), "second derivative")
    # Only the quotient uses the height and period inputs.
    comparison = json.loads(r["read"]("../periods/comparison.json", r["COMPARISON_HASH"]))
    a, b = map(Q, comparison["twice_Omega_R"])
    target = Q(405, 29**3)
    eps = Q("9e-10")
    require(0 < a <= b and 1-eps < lo/b/target < hi/a/target < 1+eps, "relative error")
    return {"cutoff": cutoff, "ordinary_second_derivative": interval,
            "relative_error_upper_bound_with_heights": "9e-10"}


if __name__ == "__main__":
    require(sys.argv[1:] in ([], ["--emit"]), "usage: check.py [--emit]")
    if not sys.argv[1:]:
        manifest()
    result = {"twist_minus_eight": companion(), "given_central_zero": given_zero()}
    encoded = json.dumps(result, sort_keys=True, indent=2) + "\n"
    if sys.argv[1:]:
        print(encoded, end="")
    else:
        require((HERE / "bounds.json").read_bytes() == encoded.encode(), "record differs")
        print("PASS: positive twist, derivative given a central zero, conditional quotient")
