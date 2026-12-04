"""Certify primary band coverage and compute the stated conditional work model."""
from fractions import Fraction as F
from math import ceil, gcd
from pathlib import Path

from recognize import DIGITS, candidates


def covered_intervals(plans):
    arcs = []
    for height, digits in plans:
        _, centers = candidates(height)
        factor = 1 + F(4, 10**digits)
        for center in centers:
            for shift in [F(1, 2), F(1), F(2)]:
                lo = max(F(1), center * shift / factor)
                hi = min(F(2), center * shift * factor)
                if lo < hi:
                    arcs.append((lo, hi))
    union = []
    for lo, hi in sorted(arcs):
        if union and lo <= union[-1][1]:
            union[-1] = (union[-1][0], max(hi, union[-1][1]))
        else:
            union.append((lo, hi))
    return union


def probability_bounds(plans):
    # For b>=a>0, (b-a)/b <= log(b/a) <= (b-a)/a.
    # log 2 lies in (0.69,0.70), e.g. by the atanh(1/3) series.
    arcs = covered_intervals(plans)
    lower = sum((b - a) / b for a, b in arcs) / F(70, 100)
    upper = sum((b - a) / a for a, b in arcs) / F(69, 100)
    return lower, upper


def root_count(height):
    # Independent oracle: take all coprime odd roots and all d,j5 offsets.
    # The allowed odd multipliers are 5^e, e=0,...,3.
    odd = [n for n in range(1, height + 1, 2) if n % 7]
    keys = set()
    for a in odd:
        for b in odd:
            if gcd(a, b) != 1:
                continue
            den = b * b
            for power in [1, 5, 25, 125]:
                num = power * a * a
                common = gcd(num, den)
                keys.add((num // common, den // common))
    return len(keys)


def work(digits):
    eps = F(1, 10**digits)
    raw_error = 2200 * eps
    entry_error = raw_error / 7680
    # Exact reference determinant and entry gradient scale in this scenario.
    assert 4 * entry_error + 2 * entry_error**2 <= F(1178, 1000) * eps / (1 + eps)
    sampling = raw_error / 2
    normal_n = ceil(25 / sampling**2)
    median_n = 33 * ceil(8 / sampling**2)
    # 54 assumed core-hours/sample; core-year = 365.25 * 24 hours.
    print(f"  raw_total={float(raw_error):.5g} raw_sampling={float(sampling):.5g}"
          f" N_gaussian={normal_n} N_median={median_n}"
          f" core_years_gaussian={float(F(54 * normal_n, 8766)):.4g}"
          f" core_years_median={float(F(54 * median_n, 8766)):.4g}")


def main():
    rows = (Path(__file__).with_name("counts.txt")).read_text().splitlines()
    for row in rows[1:]:
        height, count, alt_count = map(int, row.split())
        assert count == len(candidates(height)[1])
        assert alt_count == root_count(height)
        digits = DIGITS[height]
        low, high = probability_bounds([(height, digits)])
        previous_low, _ = probability_bounds([(height, digits - 1)])
        assert previous_low > F(1, 1000) and high < F(1, 1000)
        print(f"H={height} distinct={count} root_distinct={alt_count} digits={digits}"
              f" prob_lower_ppb={int(low * 10**9)} prob_upper_ppb={ceil(high * 10**9)}"
              f" preceding_digit_lower_ppb={int(previous_low * 10**9)}")
        work(digits)
    low, high = probability_bounds(DIGITS.items())
    print(f"all_primary_prob_ppb=[{int(low * 10**9)},{ceil(high * 10**9)}]")
    assert high + F(1, 10000) < F(1, 1000)
    print("all_primary_plus_coverage_failure_upper_ppb=" + str(ceil((high + F(1, 10000)) * 10**9)))
    root_radii = [(32, 7), (4944, 9), (507016, 10)]
    outer = sum(8 * F(n, 10**d) for n, d in root_radii) / F(69, 100)
    assert outer + F(1, 10000) < F(1, 1000)
    print(f"alternative_root_plan_union_upper_ppb={ceil(outer*10**9)}")


if __name__ == "__main__":
    main()
