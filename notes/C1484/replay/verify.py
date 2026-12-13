"""Private C1484 replay. Use --check or --write, optionally --packet PATH."""
import argparse
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
import math
from pathlib import Path
import random
import runpy
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "tail_bounds.py"
OUTPUT = ROOT / "paired.json"
ZIP_HASH = "306a93215efa5c25624117e458835c480131251214d9a85a85aeb349394bd431"
SOURCE_HASH = "efbdbe7a76bbe57b22e32115e5c37169cabdcca68d8490a71ac3070c5d2b5c51"
STEP = 100_000
SEED = 20261208
TARGET = 34_252_743
NAMES = ("global", "envelopes", "moments")
ORIGINAL = dict(case="unstructured", step=STEP, threshold=TARGET, states=2685,
                transitions=693968, ambiguous_bins=65, dense_integer_width=536283147,
                envelopes=[0.016128291446900263, 0.07280262343861409],
                moments=[0.03316317447014551, 0.03903676941355872])
ORIGINAL["global"] = [0.01570677031612925, 0.07280262343861409]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_packet(path):
    require(sha256(path.read_bytes()).hexdigest() == ZIP_HASH, "packet digest")
    prefix = "statistical-structure-packet/"
    with ZipFile(path) as z:
        require(z.read(prefix + "code/tail_bounds.py") == SOURCE.read_bytes(), "source bytes")
        rows = json.loads(z.read(prefix + "results/tail_bounds.json"))["large_cases"]
        require([r for r in rows if r["case"] == "unstructured" and r["step"] == STEP]
                == [ORIGINAL], "packet result row")


def inputs():
    # Advance the packet stream through 24 small trials and two earlier large cases.
    rng = random.Random(SEED)
    for n in (12, 20, 28, 32):
        for _ in range(6):
            for _ in range(n):
                rng.randint(-1_000_000, 1_000_000)
            rng.uniform(-2, 2)
    for jitter in (1000, 25000, 50000):
        weights = [STEP * rng.randint(1, 20) + rng.randint(-jitter, jitter)
                   for _ in range(256)]
    require(round(1.8 * math.sqrt(sum(x*x for x in weights))) == TARGET, "threshold drift")
    # Check the same rounding from integer inequalities without square roots.
    scaled = 324 * sum(x*x for x in weights)
    require(25*(2*TARGET-1)**2 < scaled < 25*(2*TARGET+1)**2, "rounding")
    return weights


def witness(weights):
    # Greedily approach the target with the suffix. Solve the remaining
    # signed sum exactly, taking the first matching masks in lexicographic order.
    goal = TARGET
    suffix = []
    for w in weights[32:]:
        sign = 1 if goal >= 0 else -1
        suffix.append(sign)
        goal -= sign*w

    def scores(ws):
        out = [0]
        for w in ws:
            out = [a+b for a in out for b in (-w, w)]
        return out

    left = {}
    for mask, value in enumerate(scores(weights[:16])):
        left.setdefault(value, mask)
    for mask, value in enumerate(scores(weights[16:32])):
        if goal-value in left:
            bits = f"{left[goal-value]:016b}{mask:016b}"
            signs = [1 if b == '1' else -1 for b in bits] + suffix
            require(len(signs) == 256 and sum(a*b for a,b in zip(signs, weights))
                    == TARGET, "observed score")
            return "".join("+" if s == 1 else "-" for s in signs)
    raise ValueError("no prefix found")


def subset_cells(weights, step):
    # Independent reference. Begin with every sign positive and choose
    # which to negate, in reverse order. Keep raw S, never residual shifts.
    coarse = [(2*w + step)//(2*step) for w in weights]
    base = sum(weights)
    scale = sum(coarse)
    rows = {0: (1, base, base*base, base, base)}
    for a, w in reversed(list(zip(coarse, weights))):
        enlarged = rows.copy()
        for q, (n, y, z, low, high) in rows.items():
            d = 2*w
            count, total, squares, l, h = enlarged.get(q+a, (0, 0, 0, base, -base))
            enlarged[q+a] = (count+n, total+y-d*n, squares+z-d*(2*y-d*n),
                             min(l, low-d), max(h, high-d))
        rows = enlarged
    cells = {scale-2*q: row for q, row in rows.items()}
    radius = sum(abs(w-a*step) for w,a in zip(weights,coarse))
    return cells, radius


def check_cells(weights, step, packet_dp, radius):
    cells, limit = subset_cells(weights, step)
    require(limit == radius and cells.keys() == packet_dp.keys(), "support")
    for q, (n, y, z, low, high) in cells.items():
        shift = q*step
        require(packet_dp[q] == (n, y-shift*n, z-2*shift*y+shift*shift*n,
                              low-shift, high-shift), "cell mismatch")
        require(cells[-q] == (n, -y, z, -high, -low), "symmetry")
    total = 1 << len(weights)
    require(sum(row[0] for row in cells.values()) == total and
            sum(row[2] for row in cells.values()) == total * sum(w*w for w in weights),
            "global moments")
    return cells


def reference(cells, step, threshold, radius):
    total = 0
    forced = possible = global_lower = global_upper = 0
    missed = excess = Fraction(0)
    ambiguous = 0
    for q, (n, y, z, low, high) in cells.items():
        total += n
        global_lower += n if step*q-radius >= threshold else 0
        global_upper += n if step*q+radius >= threshold else 0
        forced += n if low >= threshold else 0
        possible += n if high >= threshold else 0
        if low < threshold <= high:
            ambiguous += 1
            spread = n*z-y*y
            require(spread > 0, "ambiguous cell with zero variance")
            # Deduct the guaranteed exclusions and add the guaranteed inclusions.
            delta = max(0, n*threshold-y)
            missed += Fraction(n*delta*delta, spread+delta*delta)
            delta = max(0, y-n*(threshold-1))
            excess += Fraction(n*delta*delta, spread+delta*delta)
    return [(Fraction(global_lower,total), Fraction(global_upper,total)),
            (Fraction(forced,total), Fraction(possible,total)),
            ((forced+excess)/total, (possible-missed)/total)], ambiguous


def validate_small(packet):
    count = 0
    for ws, step in (([1], 2), ([1,1,2,5], 4), ([0,2,3,4,7,7,8], 5)):
        raw, radius, _ = packet['summaries'](ws, step)
        cells = check_cells(ws, step, raw, radius)
        sums = [sum(a*b for a,b in zip(ws, signs))
                for signs in product((-1, 1), repeat=len(ws))]
        for t in range(min(sums)-1, max(sums)+2):
            expected = Fraction(sum(x >= t for x in sums), len(sums))
            intervals, ambiguous = reference(cells, step, t, radius)
            result, stats = packet['bounds'](ws, step, t)
            require(result == intervals and stats["ambiguous_bins"] == ambiguous and
                    all(lo <= expected <= hi for lo,hi in result), "small enumeration")
            count += 1
    return count


def generate():
    require(sha256(SOURCE.read_bytes()).hexdigest() == SOURCE_HASH, "source digest")
    packet = runpy.run_path(str(SOURCE))
    weights = inputs()
    observed = witness(weights)
    raw, radius, work = packet["summaries"](weights, STEP)
    cells = check_cells(weights, STEP, raw, radius)
    # Count transitions independently in original order using subset support bits.
    mask, branches = 1, 0
    for w in weights:
        branches += 2 * mask.bit_count()
        mask |= mask << ((2*w+STEP)//(2*STEP))
    require(branches == work and mask.bit_count() == len(cells), "prefix support")
    result, stats = packet["bounds"](weights, STEP, TARGET)
    checked, ambiguous = reference(cells, STEP, TARGET, radius)
    require(result == checked and ambiguous == stats["ambiguous_bins"] and
            stats["transitions"] == work, "endpoint mismatch")
    row = dict(case="unstructured", step=STEP, threshold=TARGET, **stats)
    row.update({k:[float(a),float(b)] for k,(a,b) in zip(NAMES,result)})
    require(row == ORIGINAL, "original display or metrics")
    alpha = Fraction(1,20)
    require(result[1][0] < alpha < result[1][1] and result[2][1] < alpha, "decision")
    require(result[2][0] < Fraction(7, 200) < result[2][1], "inconclusive control")
    exact = {k:[[hex(t.numerator), hex(t.denominator)] for t in interval]
             for k,interval in zip(NAMES, result)}
    # Display decimals enclose the exact values by integer rounding outwards.
    scale = 10**12
    outer = {k:[int((a*scale)//1), int(-((-b*scale)//1))]
             for k,(a,b) in zip(NAMES,result)}
    obj = dict(schema=1, weights=weights, step=STEP, threshold=TARGET,
               signs=observed, radius=radius, metrics=stats, exact_hex=exact,
               outer_scale=scale, outer=outer, exhaustive_small_cases=validate_small(packet))
    return (json.dumps(obj, sort_keys=True, separators=(',', ':'))+'\n').encode('ascii')


def main():
    cli = argparse.ArgumentParser()
    action = cli.add_mutually_exclusive_group(required=True)
    action.add_argument("--write", action="store_true")
    action.add_argument("--check", action="store_true")
    cli.add_argument("--packet", type=Path)
    args = cli.parse_args()
    if args.packet:
        check_packet(args.packet)
    data = generate()
    if args.write:
        OUTPUT.write_bytes(data)
    else:
        require(OUTPUT.read_bytes() == data, "noncanonical certificate")
    obj = json.loads(data)
    print(obj["metrics"], obj["outer"], obj["exhaustive_small_cases"])


if __name__ == '__main__':
    main()
