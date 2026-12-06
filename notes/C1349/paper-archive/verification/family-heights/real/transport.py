"""Certified Green transport with the pinned heights-note recurrences."""

import argparse
from contextlib import redirect_stdout
from fractions import Fraction
import json
from pathlib import Path
import sys

parser = argparse.ArgumentParser()
parser.add_argument("piece", choices=("diagonal", "mixed", "assemble"))
parser.add_argument("source", type=Path, help="directory of verified paper inputs")
parser.add_argument("output", type=Path)
args = parser.parse_args()
sys.path.insert(0, str(args.source.resolve()))

import flint
from flint import acb, arb, ctx
import chen
import cusp
import diagonal
import infinity
import mixed
import periods

assert flint.__version__ == "0.9.0"
I = acb(0, 1)


def interval(value, places):
    scale = 10**places
    lo = int((value.lower() * scale).floor().unique_fmpz())
    hi = int((value.upper() * scale).ceil().unique_fmpz())
    assert arb(lo) / scale <= value.lower() and arb(hi) / scale >= value.upper()
    return [lo, hi]


def meet(x, y):
    assert x.overlaps(y), "the independent paths have disjoint enclosures"
    return x.intersection(y)


def retained(filename, label):
    lines = (args.source / filename).read_text().splitlines()
    (field,) = [line[len(label):] for line in lines if line.startswith(label)
                and line[len(label):].lstrip().startswith("[")]
    return arb(field.strip())


def diagonal_entry():
    order = 220
    ctx.dps, ctx.cap = 205, order
    rho = arb(27).sqrt()
    r = acb((arb(7) - rho) ** (arb(1) / 6))
    norm = (2 * arb.pi() * I)**3
    coefs = periods.candidate()
    cusp_data = cusp.gauge(coefs)
    pc, vc, _, n_cusp = diagonal.path(
        [acb(0), r], cusp.equianharmonic(), [acb(0)] * 6, cusp_data,
        order, 4, 0.008,
    )
    def polar(data, t, rows):
        columns = infinity.evaluate_columns(*rows[0], *rows[1])
        weights = [g(t) / (t**5 * norm) for g in data[-1]]
        return [sum(w * col[j] for w, col in zip(weights, columns)) for j in range(6)]

    s = acb(1) / 7
    good_data = infinity.regular_system(coefs)
    p7 = [[7 * x / r for x in pc[0]], [x * r / 7 for x in pc[1]]]
    gc = polar(cusp_data, r, pc)
    gi = polar(good_data, s, p7)
    v7 = [v - g + h for v, g, h in zip(vc, gc, gi)]

    def run(vertices, max_step=0.0025):
        return diagonal.path(vertices, p7, v7, good_data, order, 4, max_step)

    base_p, base_v, base_integral, n_chord = run([s, s + I/20, I/20, acb(0)], 0.002)
    reference = infinity.endpoint(base_p, base_v) + base_integral

    def height(p, v, integral, t):
        return (-2 * arb.pi() * (infinity.endpoint(p, v) + integral - reference).imag
                + infinity.log_supplement(t))

    old = height(p7, v7, acb(0), s)
    assert old.overlaps(retained("diagonal.txt", "AA at 7 "))
    outputs = {"seed_AA": interval(old, 18)}
    counts = {"type_II": n_cusp, "chordal": n_chord}
    for name, end, degree in [("AA", acb(2)/3, 1), ("BB", acb(1)/18, 243)]:
        answers = []
        for denom in (12, 8):
            h = I / denom
            p, v, j, steps = run([s, s + h, end + h, end])
            answer = height(p, v, j, end) / degree
            answers.append(answer)
            counts[f"{name}_1/{denom}"] = steps
            outputs[f"{name}_1/{denom}"] = interval(answer, 18)
        outputs[name] = interval(meet(*answers), 18)
    return {"places": 18, "intervals": outputs, "steps": counts,
            "digits": ctx.dps, "order": order, "radius": 4}


def mixed_entry():
    order = 360
    ctx.dps, ctx.cap = 185, order
    coefs, primitive = mixed.calibrated_initial(order)
    p7, v7 = chen.initialize(coefs, primitive, order)
    rho = arb(27).sqrt()
    root = arb(5).sqrt()
    poles = list(map(acb, (root, -root, 27/root, -27/root, rho, -rho)))
    seven, cm, end = acb(7), I*rho, acb(3)/2

    def run(vertices):
        return chen.integrate_chen_path(vertices, p7, v7, poles, coefs, order, certify=True)

    def correction(u):
        return 4860/rho * abs((u-rho)/(u+rho)).log()

    pa, va, ja, n_cm = run([seven, cm])
    reference = chen.endpoint(pa, va) + ja
    seed = -2*arb.pi()*(chen.endpoint(p7, v7) - reference).imag + correction(seven)
    assert seed.overlaps(retained("mixed.txt", "Canonical mixed value at u=7:"))
    counts = {"CM": n_cm}
    outputs = {"seed_AB": interval(seed, 18)}
    answers = []
    for label, vertices in [("rectangle", [seven, seven+3*I, end+3*I, end]),
                             ("triangle", [seven, acb(4, 4), end])]:
        p, v, j, n = run(vertices)
        answer = -2*arb.pi()*(chen.endpoint(p, v) + j - reference).imag + correction(end)
        outputs[label] = interval(answer, 18)
        counts[label] = n
        answers.append(answer)
    outputs["AB"] = interval(meet(*answers), 18)
    return {"places": 18, "intervals": outputs, "steps": counts,
            "digits": ctx.dps, "order": order, "radius": 2}


def assemble():
    ctx.dps = 100
    def input_ball(filename, label):
        obj = json.loads(Path(filename).read_text())
        lo, hi = obj["intervals"][label]
        scale = 10**obj["places"]
        return (arb(lo)/scale).union(arb(hi)/scale)

    arch = [input_ball("diagonal.json", "AA"), input_ball("mixed.json", "AB"),
            input_ball("diagonal.json", "BB")]
    table = json.loads((args.source / "matrix.json").read_text())["local_height_over_log_p_AA_AB_BB"]
    totals = arch.copy()
    for prime, row in table.items():
        for i, text in enumerate(row):
            q = Fraction(text)
            totals[i] += q.numerator * arb(int(prime)).log() / q.denominator
    signed = totals[0] * totals[2] - totals[1]**2
    regulator = abs(signed)
    assert regulator > 0 and 2 * regulator.rad() < arb("1e-6")
    return {"places": 12, "H_AA": interval(totals[0], 12), "H_AB": interval(totals[1], 12),
            "H_BB": interval(totals[2], 12), "signed_determinant": interval(signed, 12),
            "R": interval(regulator, 12)}


with redirect_stdout(sys.stderr):
    result = {"diagonal": diagonal_entry, "mixed": mixed_entry, "assemble": assemble}[args.piece]()
args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
