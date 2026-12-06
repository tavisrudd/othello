"""Recombine two certified truncated derivatives with an independent scalar interval."""
from fractions import Fraction as Q
from hashlib import sha256
from math import ceil, comb, factorial, floor, isqrt, prod
from pathlib import Path
import json
import struct

HERE = Path(__file__).resolve().parent
CURVE = [0, 0, 0, -3024, -26136]
N = 317499070821433344
LOCAL_HASH = "4fe7bf705d303fb0784d33762be79b99d26ec7a690d0ca52133b0d110e9dcd10"
COARSE_HASH = "e77f3a224096730591083ef41cb32ca92f99fbf2350453c7fd0d04aeb1754aae"
SCALAR_HASH = "a68e703ce6472892c40b5aa12e010ae7114ed1a73ba806a84c2aa39f3eb97167"
COMPARISON_HASH = "143a349a360c77b7222286d9f54f8f463e72524831fb5bc5766aab6c567bc7d7"


def require(ok, why):
    if not ok:
        raise ValueError(why)


def read(name, expected_hash=None):
    data = (HERE / name).read_bytes()
    if expected_hash is not None:
        require(sha256(data).hexdigest() == expected_hash, name)
    return data


def endpoints(lo, hi, digits=15):
    scale = 10**digits
    def render(n):
        whole, part = divmod(abs(n), scale)
        return f"{'-' if n < 0 else ''}{whole}.{part:0{digits}d}"
    return [render(floor(lo * scale)), render(ceil(hi * scale))]


def records(data, cutoff, derivative):
    suffix = ".derivatives" if derivative else ""
    fmt = f"ergodis.symmetric-power-l{suffix}.v1"
    version, magic, header, idlen, reserved, size, source = struct.unpack_from("<I8sIIIQ32s", data)
    require((version, magic, reserved, size) == (1, b"ERGDENS\0", 0, len(data)-header)
            and idlen == len(fmt) and data[64:header] == fmt.encode().ljust(header-64, b"\0"),
            "dense framing")
    bits, smooth = (3, "3ff0000000000000") if derivative else (6, "3ff0000000000000,3ff4000000000000")
    suffix = "derivative_order=2\n" if derivative else ""
    request = (f"{fmt}\ncurve={CURVE}\nlocal_sha256={LOCAL_HASH}\ncutoff={cutoff}\n"
               f"twice_s=6\nsmoothings={smooth}\nbits={bits}\nd1=12\n{suffix}")
    require(source == sha256(request.encode()).digest(), "dense source identity")
    require(list(struct.unpack_from("<5q", data, header+64)) == CURVE, "curve")
    counts = (3, 3, 3) if derivative else (3, 2, 1)
    require(struct.unpack_from("<8Q", data, header) == (5, 6, cutoff, bits, 12, *counts),
            "dense request")
    st = struct.Struct("<Q5d" if derivative else "<5d")
    count = 3 if derivative else 2
    rows = []
    for k, row in enumerate(st.iter_unpack(data[-count*st.size:])):
        if derivative:
            order, *row = row
            require(order == k, "derivative order")
        t, tlo, thi, lo, hi = map(Q, row)
        require(t == (Q(5, 4) if not derivative and k else 1)
                and lo <= tlo <= thi <= hi, "intervals or smoothing")
        rows.append((tlo, thi, lo, hi))
    return rows


def moment_tail(cutoff):
    # Shifting six Γ_R factors by 16 gives a rational coefficient times π^-48.
    sigma = 16
    starts = [Q(1, 2), 1, 1, Q(3, 2), Q(3, 2), 2]
    rising = prod(x + j for x in starts for j in range(8))
    require(rising == Q(prod(factorial(k) for k in [16, 17, 18]), 2**49), "gamma ratio")
    gamma_ratio_upper = rising / Q("3.14")**48
    a, b = Q(33, 2), Q(31, 2)
    require(1 <= cutoff < 2**34, "log M < 24 required")
    log_upper = 24
    polynomial = sum(Q(comb(5, j) * log_upper**i, factorial(i)) / b**(j-i+1)
                     for j in range(6) for i in range(j+1))
    root_upper = isqrt(cutoff-1) + 1
    return Q(4, sigma**2) * gamma_ratio_upper * N**8 * a * Q(root_upper, cutoff**16) * polynomial


def exp_lower(x, terms=None):
    terms = terms or int(4 * x) + 40
    # Partial Taylor sums of exp at x >= 0 are lower bounds.
    total, term = Q(0), Q(1)
    for k in range(terms):
        total += term
        term = term * x / (k + 1)
    return total


def exp_upper(x, terms=None):
    terms = terms or int(4 * x) + 40
    # For 0 <= x and remainder ratio r < 1: exp(x) <= S_K / (1 - x^(K+1)/(K+1)!).
    ratio = Q(x)**terms / factorial(terms)
    require(ratio < 1, "exp upper bound")
    return exp_lower(x, terms) / (1 - ratio)


def log_upper(c, u):
    require(c < exp_lower(u), "log upper bound")
    return u


def log_lower(c, v):
    require(exp_upper(v) < c, "log lower bound")
    return v


def coefficient_bounds():
    """Rational proof of 0 < C < 235 for C = ((log g)'(3))^2 - (log g)''(3)."""
    pi_lo, pi_hi = Q(314159, 100000), Q(314160, 100000)
    log_n_hi = log_upper(N, Q("40.2993"))
    log_2pi_lo = log_lower(2 * pi_lo, Q("1.8378"))
    log_2pi_hi = log_upper(2 * pi_hi, Q("1.8380"))
    # Euler's constant: H_n - log n - 1/(2n) < gamma < H_n - log n.
    n = 1000
    harmonic = sum(Q(1, k) for k in range(1, n + 1))
    log_n_upper = log_upper(n, Q("6.90776"))
    log_n_lower = log_lower(n, Q("6.90775"))
    gamma_lo = harmonic - log_n_upper - Q(1, 2 * n)
    gamma_hi = harmonic - log_n_lower
    log_n_lo = log_lower(N, Q("40.2992"))
    first_hi = log_n_hi / 2 - 3 * log_2pi_lo - 3 * gamma_lo + Q(5, 2)
    first_lo = log_n_lo / 2 - 3 * log_2pi_hi - 3 * gamma_hi + Q(5, 2)
    second_lo, second_hi = pi_lo**2 / 2 - Q(9, 4), pi_hi**2 / 2 - Q(9, 4)
    require(first_lo > 0 and second_lo > 0, "signs")
    lo, hi = first_lo**2 - second_hi, first_hi**2 - second_lo
    require(0 < lo and hi < 235, "coefficient bound")
    return lo, hi


def refine(cutoff, rows, scalar, comparison):
    tlo, thi, _, _ = rows[0]
    dlo, dhi, full_lo, full_hi = rows[2]
    scalar_difference = max(abs(scalar[0] - thi), abs(scalar[1] - tlo))
    moment = moment_tail(cutoff)
    error = 235 * scalar_difference + moment
    lo, hi = dlo - error, dhi + error
    require(full_lo < lo <= hi < full_hi and 0 < hi-lo < Q("1e-6"), "refinement gate")
    factor_lo, factor_hi = map(Q, comparison["twice_Omega_R"])
    q = Q(405, 29**3)
    candidates = list(map(Q, comparison["all_shape_candidates"]))
    require(len(candidates) == len(set(candidates)) == comparison["shape_count"] == 31,
            "imported candidate set")
    def intersecting(lower, upper):
        return [str(x) for x in candidates if factor_lo*x <= upper and lower <= factor_hi*x]

    direct_survivors = intersecting(full_lo, full_hi)
    if cutoff == 14600000000:
        require(direct_survivors == [str(q)], "direct native interval candidate test")
    survivors = intersecting(lo, hi)
    require(survivors == [str(q)] and lo <= factor_lo*q <= factor_hi*q <= hi, "candidate test")
    return {
        "cutoff": cutoff,
        "truncated_Lpp": endpoints(dlo, dhi),
        "scalar_difference_abs_upper": endpoints(0, scalar_difference, 20)[1],
        "second_moment_tail_propagated_upper": endpoints(0, moment, 20)[1],
        "refined_Lpp": endpoints(lo, hi),
        "refined_width_upper": endpoints(0, hi-lo, 18)[1],
        "refined_q": endpoints(lo/factor_hi, hi/factor_lo, 18),
        "predicted_Lpp_405_over_29_cubed": endpoints(factor_lo*q, factor_hi*q),
        "direct_surviving_candidate_count": len(direct_survivors),
        "surviving_bounded_shape_candidates": survivors,
    }


def target_bands(comparison):
    direct = json.loads(read("direct.json"))
    lo, hi = map(Q, direct["ordinary_derivatives"]["2"]["native_outward_full_decimal"])
    regulator = json.loads(read("../heights/regulator.json",
        "a973e1fa01a864e2d1400b07fd7d1ee6778e4b7faafdbf6f6a5cafb07de058c6"))
    rlo, rhi = [Q(n, 10**regulator["places"]) for n in regulator["R"]]
    olo, ohi = map(Q, comparison["Omega"])
    flo, fhi = 2 * olo * rlo, 2 * ohi * rhi
    table_lo, table_hi = map(Q, comparison["twice_Omega_R"])
    require(0 < flo <= table_lo <= table_hi <= fhi, "period-regulator product")
    direct_q = endpoints(lo/fhi, hi/flo, 18)
    require(direct_q == endpoints(lo/table_hi, hi/table_lo, 18), "independent q division")
    bands = dict(comparison["shape_first"])
    targets = read("../criterion/targets.txt",
        "1beed83843abf95cd7314620938bc270a3eba7844e2ab51dbadadec8e1736807").decode().splitlines()
    outcomes = {}
    for row in targets[:2]:
        frac, *_, low, high = row.split()
        q = Q(frac)
        require([low, high] == bands[frac] and Q(low) <= flo*q <= fhi*q <= Q(high),
                "target band")
        hits = lo <= Q(high) and Q(low) <= hi
        require(hits == (lo/fhi <= q <= hi/flo), "direct quotient and band tests disagree")
        outcomes[frac] = {"Lpp_band": [low, high], "intersects_direct_Lpp": hits}
    require({q: r["intersects_direct_Lpp"] for q, r in outcomes.items()}
            == {"405/24389": True, "289/17400": False}, "pairwise band separation")
    return {"direct_q": direct_q,
            "R": endpoints(rlo, rhi, regulator["places"]),
            "recomputed_twice_Omega_R": endpoints(flo, fhi, 30),
            "bands": outcomes, "pairwise_band_separation": "passes"}


def main():
    read("sym5.local", LOCAL_HASH)
    comparison = json.loads(read("../periods/comparison.json", COMPARISON_HASH))
    old = records(read("coarse-derivative.cert", COARSE_HASH), 10**10, True)
    old_report = json.loads(read("coarse-summary.json"))
    require(read("coarse-summary.json") == read("coarse-replay.json") and old_report["certificate_sha256"] == COARSE_HASH,
            "coarse derivative check")
    for k, (_, _, lo, hi) in enumerate(old):
        outer_lo, outer_hi = map(Q, old_report["ordinary_derivatives"][str(k)])
        require(outer_lo <= lo <= hi <= outer_hi, "coarse printed bounds")
    scalar_rows = records(read("central-value.cert", SCALAR_HASH), 2*10**10, False)
    scalar = scalar_rows[0][2:]
    require(max(abs(x) for x in scalar) < Q("4.26e-10"), "scalar bound")
    results = [refine(10**10, old, scalar, comparison)]
    direct = records(read("direct.cert"), 14600000000, True)
    results.append(refine(14600000000, direct, scalar, comparison))
    c_lo, c_hi = coefficient_bounds()
    print(json.dumps({"scalar_L": endpoints(*scalar, 19),
                      "C_bounds": [str(float(c_lo))[:10], str(float(c_hi))[:10]],
                      "results": results,
                      "stage_3": target_bands(comparison)}, indent=2))


if __name__ == "__main__":
    main()
