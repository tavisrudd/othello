#!/usr/bin/env python3
"""Exploratory separable theta-ratio proxy; no claim about the Fano section."""
import cmath
import math
import random
import time

T = 0.131733450952141295
R = 0.5
SHIFT = (0.07, 0.13, 0.19, 0.23, 0.31)

def lognorm(x, y, level, shift, cutoff):
    x += shift
    # The Gaussian factor is incorporated termwise for stability.
    s = sum(cmath.exp(complex(-math.pi * level * T * (n + y) ** 2,
                              math.pi * level * R * n * n
                              + 2 * math.pi * level * n * (x + R * y)))
            for n in range(-cutoff, cutoff + 1))
    return math.log(abs(s))

def value(point, cutoff):
    total = 0.0
    for (x, y), shift in zip(point, SHIFT):
        total += 2 * lognorm(x, y, 3, shift, cutoff)
        total += 2 * lognorm(-x, -y, 3, shift, cutoff)
        total -= 12 * lognorm(x, y, 1, 0.0, cutoff)
    return total

def main():
    rng = random.Random(1339)
    n = 8192
    points = [[(rng.random(), rng.random()) for _ in range(5)] for _ in range(n)]
    t0 = time.perf_counter()
    values = [value(p, 8) for p in points]
    elapsed = time.perf_counter() - t0
    mean = sum(values) / n
    variance = sum((v - mean) ** 2 for v in values) / (n - 1)
    discrepancy = max(abs(values[i] - value(points[i], 12)) for i in range(128))
    print(f'points={n} seed=1339')
    print(f'mean={mean:.9f} variance={variance:.9f} sd={math.sqrt(variance):.9f}')
    print(f'elapsed_seconds={elapsed:.4f} microseconds_per_point={elapsed/n*1e6:.3f}')
    print(f'cutoff_8_vs_12_max_abs_first_128={discrepancy:.3g}')
    print(f'nominal_95pct_margin={1.96*math.sqrt(variance/n):.6f}')
    target = 1e-6
    needed = (1.96 * math.sqrt(variance) / target) ** 2
    print(f'proxy_samples_for_absolute_1e-6={needed:.4g}')
    print(f'proxy_serial_years_at_measured_rate={needed * elapsed / n / (365.25*86400):.4g}')

if __name__ == '__main__':
    main()
