"""Enclose the central derivatives of the Fricke seed's descended elliptic factors.

The prime table supplies exact rows p a b with a_p = a + b sqrt(3).
In trace-sum mode the inert rows above cutoff/19 may be placeholders.
"""

import argparse
from array import array
from hashlib import sha256
import json
from math import isqrt
from pathlib import Path

from sage.all import EllipticCurve, RealBallField, kronecker, pari, prime_range


LEVEL = 2**8 * 7**2 * 11**2 * 47**2 * 349
BAD_COEFFICIENTS = {2: 0, 7: 0, 11: 0, 47: 0, 349: -1}
FIRST_GOOD_INERT = 19
PRECISION = 104
DECIMAL_PLACES = 15
DIRECT_TERMS = 2048
BLOCK_DIVISOR = 96
REAL = RealBallField(PRECISION)


def read_prime_table(raw, cutoff):
    rows = [tuple(map(int, line.split())) for line in raw.splitlines()]
    if not rows or any(len(row) != 3 for row in rows):
        raise ValueError("Use one row of three integers for each prime")
    if cutoff is None:
        cutoff = rows[-1][0]
    if cutoff < 2:
        raise ValueError("The cutoff must be at least 2")
    primes = list(map(int, prime_range(cutoff+1)))
    selected = [row for row in rows if row[0] <= cutoff]
    if [p for p, _, _ in selected] != primes:
        raise ValueError("The table must list every prime through the cutoff in order")
    for p, a, b in selected:
        if p in BAD_COEFFICIENTS:
            if (a, b) != (BAD_COEFFICIENTS[p], 0):
                raise ValueError(f"Incorrect bad Euler coefficient at {p}")
            continue
        character = kronecker(376, p)
        if (character == 1 and b) or (character == -1 and a) or a*a+3*b*b > 4*p:
            raise ValueError(f"Coefficient at {p} fails the inner-twist or size condition")
    return cutoff, selected


def coefficients(rows, cutoff, bad):
    """Apply the exact Hecke recurrence in the basis 1, sqrt(3)."""
    least = array("I", [0])*(cutoff+1)
    rational = array("q", [0])*(cutoff+1)
    irrational = array("q", [0])*(cutoff+1)
    rational[1] = 1
    for p, a, b in rows:
        rational[p], irrational[p] = a, b
        if p <= isqrt(cutoff):
            for n in range(p*p, cutoff+1, p):
                if not least[n]:
                    least[n] = p
    for n in range(2, cutoff+1):
        p = least[n]
        if not p:
            continue
        m = n//p
        a, b = rational[p], irrational[p]
        rational[n] = a*rational[m]+3*b*irrational[m]
        irrational[n] = a*irrational[m]+b*rational[m]
        if m % p == 0 and p not in bad:
            rational[n] -= p*rational[m//p]
            irrational[n] -= p*irrational[m//p]
    return rational, irrational


def exponential_integral(x):
    return REAL.zero().gamma_inc(x)


def weight_taylor(left, scale):
    """Taylor coefficients through order three and an upper fourth remainder."""
    x = left/scale
    g = exponential_integral(x)
    decay = (-x).exp()
    return (
        g/left,
        -(g+decay)/left**2,
        (2*g+(3+x)*decay)/(2*left**3),
        -(6*g+(11+5*x+x*x)*decay)/(6*left**4),
        (24*g+(50+26*x+7*x*x+x**3)*decay)/(24*left**5),
    )


def weighted_sum(values, scale):
    """Use exact moments and a remainder bound for the completely monotone weight."""
    cutoff = len(values)-1
    direct = min(cutoff, DIRECT_TERMS)
    total = sum((values[n]*exponential_integral(n/scale)/n
                 for n in range(1, direct+1) if values[n]), REAL.zero())
    error = REAL.zero()
    left = direct+1
    while left <= cutoff:
        right = min(cutoff+1, left+max(1, left//BLOCK_DIVISOR))
        m0, m1, m2, m3, absolute_m4 = 0, 0, 0, 0, 0
        for offset, value in enumerate(values[left:right]):
            first = offset*value
            square = offset*offset
            m0 += value
            m1 += first
            m2 += square*value
            m3 += square*first
            absolute_m4 += square*square*abs(value)
        w0, w1, w2, w3, remainder = weight_taylor(left, scale)
        total += w0*m0+w1*m1+w2*m2+w3*m3
        error += remainder*absolute_m4
        left = right
    return total, error


def derivative_tail(cutoff, scale):
    """Bound one embedding's tail using Deligne and divisor counts on blocks."""
    # A block length of about scale/16 improves the geometric estimate.
    block = max(1, int((scale/16).upper().ceil()))
    end = REAL(cutoff+block)
    divisor_bound = block*(2+end.log())+2*end.sqrt()
    start = REAL(cutoff)
    return (2*scale*divisor_bound*(-start/scale).exp()
            / (start*start.sqrt()*(-(-REAL(block)/scale).expm1())))


def decimal(value):
    negative = "-" if value < 0 else ""
    whole, fractional = divmod(abs(int(value)), 10**DECIMAL_PLACES)
    return f"{negative}{whole}.{fractional:0{DECIMAL_PLACES}d}"


def upper_bound(value):
    return decimal((value*10**DECIMAL_PLACES).upper().ceil())


def enclosure(center, radius):
    lower = ((center-radius)*10**DECIMAL_PLACES).lower().floor()
    upper = ((center+radius)*10**DECIMAL_PLACES).upper().ceil()
    return {"lower": decimal(lower), "upper": decimal(upper),
            "excludes_zero": bool(lower > 0 or upper < 0)}


def certificate(raw, cutoff, both):
    cutoff, rows = read_prime_table(raw, cutoff)
    assert all(p in BAD_COEFFICIENTS for p in prime_range(FIRST_GOOD_INERT)
               if kronecker(376, p) == -1)
    rational, irrational = coefficients(rows, cutoff, BAD_COEFFICIENTS)
    scale = REAL(LEVEL).sqrt()/(2*REAL.pi())
    r, r_error = weighted_sum(rational, scale)
    tail = derivative_tail(cutoff, scale)
    if both:
        b, b_error = weighted_sum(irrational, scale)
        root = REAL(3).sqrt()
        taylor_error = 2*(r_error+root*b_error)
        results = {"sqrt3_positive": enclosure(2*(r+root*b), tail+taylor_error),
                   "sqrt3_negative": enclosure(2*(r-root*b), tail+taylor_error)}
    else:
        taylor_error = 4*r_error
        results = {"sum": enclosure(4*r, 2*tail+taylor_error)}
    return {
        "level": LEVEL,
        "cutoff": cutoff,
        "prime_count": len(rows),
        "prime_table_sha256": sha256(raw).hexdigest(),
        "mode": "both_embeddings" if both else "trace_sum",
        "max_needed_inert_prime": cutoff if both else cutoff//FIRST_GOOD_INERT,
        "arb_precision_bits": PRECISION,
        "tail_bound_per_embedding": upper_bound(tail),
        "taylor_error_bound_per_interval": upper_bound(taylor_error),
        "derivative_intervals": results,
    }


def self_test():
    """Compare the blocked summation and analytic normalization independently."""
    scale = REAL(LEVEL).sqrt()/(2*REAL.pi())
    values = [0]+[(i*13) % 41-20 for i in range(1, 7001)]
    blocked, error = weighted_sum(values, scale)
    direct = sum((values[n]*exponential_integral(REAL(n)/scale)/n
                  for n in range(1, len(values))), REAL.zero())
    assert abs(direct-blocked) < error

    curve = EllipticCurve([0, 0, 1, -1, 0])
    assert curve.conductor() == 37 and curve.root_number() == -1
    cutoff = 64
    rows = [(int(p), int(curve.ap(p)), 0) for p in prime_range(cutoff+1)]
    rational, _ = coefficients(rows, cutoff, {37})
    assert all(a == curve.an(i) for i, a in enumerate(rational) if i)
    scale = REAL(37).sqrt()/(2*REAL.pi())
    derivative, taylor = weighted_sum(rational, scale)
    interval = enclosure(2*derivative, 2*taylor+derivative_tail(cutoff, scale))
    pari.set_real_precision(60)
    reference = REAL(str(pari.lfun(pari.lfuncreate(pari(curve)), 1, 1)))
    assert REAL(interval["lower"]) < reference < REAL(interval["upper"])
    return {"blocked_matches_direct_arb": True, "multiplicativity_matches_37a1": True,
            "37a1_interval_contains_pari_lfun": True, "37a1_interval": interval}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--prime-table", type=Path)
    mode.add_argument("--self-test", action="store_true")
    parser.add_argument("--cutoff", type=int)
    parser.add_argument("--both", action="store_true")
    args = parser.parse_args()
    result = self_test() if args.self_test else certificate(args.prime_table.read_bytes(), args.cutoff,
                                                           args.both)
    print(json.dumps(result, sort_keys=True, separators=(",", ":")))
