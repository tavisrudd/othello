"""Replay the circle tests and assemble the four local matrices in fixed frames."""

from fractions import Fraction as Q
import json
from pathlib import Path
import subprocess


def read_data(name):
    return (Path("inputs") / name).read_text()


def order(x, p):
    x = Q(x)
    assert x
    n, d = x.numerator, x.denominator
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return v


def initial(p, coefficients):
    v = min(order(a, p) for a in coefficients if a)
    residues = [c // (p**v) % p for c in coefficients]
    assert sum(r != 0 for r in residues) == 1
    return (v, *residues)


# Write each rational function of a unit T as a quotient of polynomials in T^2.
# The two values at T^2=0,1 recover the entire affine polynomial.
def forms(p, name, t_squared):
    u_squared = Q(t_squared, 4) if p == 2 else 9 * t_squared
    scale = 4 if p == 2 else 1
    num, den = scale * (5 * u_squared - 729), scale * (u_squared - 5)
    if name == "w":
        num, den = 729 * den, num
    result = {
        "num": num,
        "den": den,
        "27num": num + 27 * den,
        "243num": num + 243 * den,
    }
    assert all(Q(x).denominator == 1 for x in result.values())
    return {k: int(x) for k, x in result.items()}


def verify_probes():
    result = {}
    native = Path("probes.txt").read_text().splitlines()
    seen = []
    for p in (2, 3):
        for name in ("z", "w"):
            f0, f1 = forms(p, name, 0), forms(p, name, 1)
            inferred = {}
            for key in f0:
                v, r0, r2 = initial(p, [f0[key], f1[key] - f0[key]])
                seen.append(f"initial,{p},{name}_{key},{v},{r0},{r2}")
                inferred[key] = v
            par = inferred["num"] - inferred["den"]
            plus27 = inferred["27num"] - inferred["den"]
            j = 3 * (inferred["243num"] - inferred["den"]) + plus27 - 3 * par
            result[f"{p}:{name}"] = [par, plus27, j]
            seen.append(f"chart,{p},{name},{par},{plus27},{j}")
        # Exercise every native positive/negative control through rational substitution.
        f0, f1 = forms(p, "z", 0)["num"], forms(p, "z", 1)["num"]
        degree, r0, r2 = initial(p, [f0, f1 - f0])
        seen.append(f"initial,{p},z_circle,{degree},{r0},{r2}")
        for sign in (1, -1):
            for t in range(1, 7):
                sample = forms(p, "z", (sign * t) ** 2)["num"]
                for delta in (0, 1):
                    unit = t % p != 0
                    lead = sample // p**degree % p != 0
                    valid = (
                        unit
                        and sample != 0
                        and order(sample, p) == degree + delta
                        and lead
                    )
                    seen.append(
                        f"case,{sign},{p},{t},{int(unit)},{int(lead)},{delta},{int(valid)}"
                    )
    assert sorted(native) == sorted(seen)
    return result


def one_line(source, prefix):
    (line,) = [s for s in source.splitlines() if s.startswith(prefix)]
    return line


def matrix():
    diags = read_data("diagonal-orders.txt")
    blocks = {}
    for p in (2, 3):
        _, _, a, b = one_line(diags, f"coefficients,{p},").split(",")
        blocks[p] = [Q(a), Q(0), Q(b)]
    exceptional = one_line(read_data("exceptional-orders.txt"), "normalization,").split(
        ","
    )
    factors = {k: int(v) for k, v in (x.split("=") for x in exceptional[1:])}
    ab = Q(2 * factors["m"], factors["norm_degree"] * factors["2N"])
    assert ab == Q(factors["nu"], factors["2N"]) == factors["coefficient"]
    blocks[11] = [Q(0), ab, Q(0)]
    walls = json.loads(read_data("multiplicative-corners.json"))
    blocks[29] = list(map(Q, walls["family_height"]))
    assert blocks[29][2] == Q(walls["family_BB_valuation_mean"]) / 7680
    assert Q(walls["family_BB_vertex"]) + Q(walls["relative_BB_mean"]) == Q(
        walls["family_BB_valuation_mean"]
    )
    assert blocks == {
        2: [0, 0, 0],
        3: [46656, 0, 384],
        11: [0, 144, 0],
        29: [0, 0, -Q(3040, 9)],
    }
    return {p: list(map(str, entries)) for p, entries in blocks.items()}


counter = {}
for p in (2, 3):
    u = Q(3, 2)
    eta = u * (1 + p**2)
    positive = (u - eta) / (u + eta)
    negative = (-u - eta) / (-u + eta)
    assert positive * negative == 1 and order(eta, p) == order(u, p)
    counter[p] = order(positive, p)
assert counter == {2: 1, 3: 2}
print(
    json.dumps(
        {
            "chart_orders_parameter_plus27_j": verify_probes(),
            "local_height_over_log_p_AA_AB_BB": matrix(),
            "deck_reciprocal_control_with_divisor_on_circle": counter,
        },
        indent=2,
        sort_keys=True,
    )
)
