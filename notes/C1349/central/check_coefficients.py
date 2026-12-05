"""Independently verify the linked Rust coefficient routines through their C ABI."""
import ctypes
from math import isqrt
from pathlib import Path
import sys

library = ctypes.CDLL(str(Path(sys.argv[1]).resolve()))
prime_coefficient = library.pilot_sym5_prime
prime_coefficient.argtypes = [ctypes.c_uint32, ctypes.c_int32]
prime_coefficient.restype = ctypes.c_double
prime_power_coefficient = library.pilot_sym5_prime_power
prime_power_coefficient.argtypes = [ctypes.c_uint32, ctypes.c_int32, ctypes.c_uint32]
prime_power_coefficient.restype = ctypes.c_double


def direct_local_series(p, trace, order):
    """Multiply six inverse linear factors in Z[x]/(x² - trace*x + p)."""
    def add(left, right):
        return (left[0] + right[0], left[1] + right[1])

    def multiply(left, right):
        ac = left[0] * right[0]
        cross = left[0] * right[1] + left[1] * right[0]
        bd = left[1] * right[1]
        return (ac - p * bd, cross + trace * bd)

    alpha = [(1, 0)]
    beta = [(1, 0)]
    for _ in range(5):
        alpha.append(multiply(alpha[-1], (0, 1)))
        beta.append(multiply(beta[-1], (trace, -1)))
    series = [(1, 0)] + [(0, 0)] * order
    for j in range(6):
        root = multiply(alpha[5 - j], beta[j])
        for k in range(1, order + 1):
            series[k] = add(series[k], multiply(root, series[k - 1]))
    if any(linear for _, linear in series):
        raise SystemExit("The six-root product failed conjugation symmetry")
    return [constant for constant, _ in series]


small_checks = 0
for p in (5, 7, 11, 13, 17, 19, 23, 31, 37, 41, 43, 47):
    exponents = [k for k in range(1, 6) if p**k <= 5000]
    for trace in range(-isqrt(4 * p), isqrt(4 * p) + 1):
        expected = direct_local_series(p, trace, exponents[-1])
        for exponent in exponents:
            observed = prime_power_coefficient(p, trace, exponent)
            if observed != expected[exponent]:
                raise SystemExit(f"Prime-power disagreement at {(p, trace, exponent)}")
            small_checks += 1

large_checks = 0
for p in (3167, 43481, 100000007, 268435459, 1000000007, 1890058229):
    bound = isqrt(4 * p)
    for trace in (-bound, -bound + 1, -isqrt(p), -1, 0, 1, isqrt(p), bound - 1, bound):
        expected = direct_local_series(p, trace, 1)[1]
        if prime_coefficient(p, trace) != float(expected):
            raise SystemExit(f"Prime conversion disagreement at {(p, trace)}")
        large_checks += 1

print(f"Checked {small_checks} small prime-power coefficients and {large_checks} large-prime coefficients")
