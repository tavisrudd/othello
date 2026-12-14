"""Replay C1349's geometric tests on the two z markings at 257."""
import argparse
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parents[1] / "C1349" / "graphs" / "geometry"))
import check as pilot


def require(test, label):
    if not test:
        raise ValueError(label)


def replay_tensor(p, ell):
    path = HERE.parents[2] / "papers/sym5-fano-selmer/verification/graph-two-traces-71.gp"
    source, marker, _ = path.read_text().partition("my(cupScale=4,")
    require(marker and source.count("Mod(71,modulus)") == 2 and
            source.count("my(modulus=29,") == 1, "seed script drift")
    source = source.replace("my(modulus=29,", f"my(modulus={ell},")
    source = source.replace("Mod(71,modulus)", f"Mod({p},modulus)")
    source += """
print([lift(ratio),lift(4*2*ratio)]);
}
iferr(verify_graph(),err,print(err);quit(1));
"""
    result = json.loads(pilot.run(["gp", "-fq"], source))
    require(result == [ell-1, ell-8], "graph ratio or multiplier")
    return dict(graph_over_measurement=result[0], root_multiplier=result[1])


def certify(rpc):
    p, ell = 257, 89
    params = {"z": 261 % p, "w": 81*pow(29, -1, p) % p}
    models = {f"{name}_{kind}": coefficients(p, z)
              for name, z in params.items()
              for kind, coefficients in (("root", pilot.root_coefficients),
                                         ("quotient", pilot.quotient_coefficients))}
    models["short"] = (-3024 % p, -26136 % p)
    traces = pilot.elliptic_traces(rpc, p, models)
    require(set(traces.values()) == {-9}, "trace mismatch")
    for name, (a, b) in models.items():
        count = 1 + sum(1 for x in range(p) for y in range(p)
                        if (y*y - x**3 - a*x - b) % p == 0)
        require(count == 3*ell, name)
    pilot.check_transports(p, params, models)
    require(tuple(a*pow(96, -e, p) % p for a, e in zip(models["z_quotient"], (4, 6)))
            == models["short"], "quotient scaling")
    order = next(i for i in range(1, ell) if pow(p, i, ell) == 1)
    contraction = (p-1)**2 * pow(10, -1, ell) % ell
    cancellation = (5*p**2 + 6*p + 5) % ell
    require(order == 44 and contraction and cancellation == 0, "tensor test")
    rows = []
    a, b = models["z_root"]
    for s in (2, -2):
        require(s*s % p == params["z"], "marking")
        t, f, disc, first, second = json.loads(pilot.run(
            ["gp", "-fq", str(pilot.HERE / "charts.gp")],
            f"print(marking({p},{s},[{a},{b}]))\n"))
        m, k = (t*t+3*t+9) % p, 18*(s*s+3)*pow(s-1, -1, p) % p
        require((t*(s-1)-6) % p == 0 and m*k % p != 0, "chart")
        dims = pilot.jacobian_dimensions("Singular", p, t)
        rows.append(dict(s=s, t=t, m=m, k=k, f_constant_first=f, discriminant=disc,
                         bad_cone_dimensions=dims, incidence=[first, second]))
    counts = pilot.class_counts(p, traces["z_root"])
    return dict(p=p, ell=ell, z=261, models=models, traces=traces, curve_order=3*ell,
                ord_ell_p=order, contraction=contraction, cancellation=cancellation,
                markings=rows, expected_fixed=[counts[0], counts[3]],
                tensor=replay_tensor(p, ell))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rpc", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = json.dumps(certify(args.rpc.resolve(strict=True)), indent=2, sort_keys=True) + "\n"
    if args.check:
        require(data.encode() == (HERE / "certificate.json").read_bytes(), "replay")
    else:
        print(data, end="")
