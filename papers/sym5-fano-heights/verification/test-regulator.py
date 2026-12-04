"""Apply the prespecified two-stage test. Inputs are an independent positive interval."""
import argparse
from fractions import Fraction
from recognize import candidates, compare, parse_positive_fraction

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("low", type=parse_positive_fraction)
parser.add_argument("high", type=parse_positive_fraction)
parser.add_argument("--height", choices=[10, 100, 1000], type=int, default=100)
args = parser.parse_args()
if args.low > args.high:
    parser.error("regulator lower bound exceeds upper bound")
q_lo = Fraction("11.7780045106") / args.high
q_hi = Fraction("11.7780053908") / args.low
_, first = candidates(min(100, args.height))
looks = [(first, 6)]
if args.height == 1000:
    _, all_centers = candidates(1000)
    looks.append(({k: v for k, v in all_centers.items() if k not in first}, 7))
results = [compare(q_lo, q_hi, centers, digits) for centers, digits in looks]
intersections = sum(result[1] for result in results)
if intersections == 0:
    print("MISS")
elif intersections > 1:
    print("AMBIGUOUS")
else:
    status, _, candidate = next(result for result in results if result[1] == 1)
    print(status, "center =", candidate.center)
