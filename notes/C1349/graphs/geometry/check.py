"""Certify the two-prime pilot's smooth models, edge charts and Lefschetz counts."""

import argparse
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parents[2] / "C1331" / "k1-native"))
from trace import class_counts, elliptic_traces, root_coefficients

MARKINGS = {167: {"z": 42, "w": 108}, 223: {"z": 22, "w": 133}}


def run(command, source):
    result = subprocess.run(command, input=source, text=True, capture_output=True, check=True)
    if result.stderr:
        raise RuntimeError(result.stderr)
    return result.stdout


def jacobian_dimensions(singular, p, t):
    source = f"""
ring R = {p},(a,b,x,y,w),dp;
number t = {t};
poly C = t*(a^3+a^2*b-2*a*b^2-b^3)-3*a*b*(a+b)+(3*a-t*b)*x^2;
poly Q = (t*a+(t+3)*b)*(-(t+3)*a-3*b)-t^2*x^2;
poly F = C+(t*a+(t+3)*b)*y^2-((t+3)*a+3*b)*w^2+2*t*x*y*w;
print(dim(std(jacob(F))));
ideal J = ideal(diff(C,a),diff(C,b),diff(C,x),y,w);
print(dim(std(J)));
matrix M = jacob(ideal(C,Q));
ideal N = C,Q,y,w,minor(M,2);
print(dim(std(N)));
quit;
"""
    dimensions = list(map(int, run([singular, "-q"], source).split()))
    if dimensions != [0, 0, 0]:
        raise ValueError(f"singular or nontransverse models at p={p}, t={t}: {dimensions}")
    return dict(zip(("threefold", "discriminant_cubic", "nontransverse_intersection"), dimensions))


def quotient_coefficients(p, z):
    d = z - 5
    return (-27*d**2*(z+27)*(z+243) % p,
            54*d**3*(z+27)*(z*z-486*z-19683) % p)


def check_transports(p, params, models):
    for source, z in params.items():
        a4, a6 = models[f"{source}_root"]
        kernel_x = 3*(z-5)*(z+27) % p
        division_polynomial = (
            3*kernel_x**4 + 6*a4*kernel_x**2 + 12*a6*kernel_x - a4**2
        )
        if division_polynomial % p != 0:
            raise ValueError("invalid three-isogeny kernel")
        expected = ((a4 - 10*(3*kernel_x**2 + a4)) % p,
                    (a6 - 14*(5*kernel_x**3 + 3*a4*kernel_x + 2*a6)) % p)
        if expected != models[f"{source}_quotient"]:
            raise ValueError("Vélu quotient disagrees with the specified model")
    scale = 9*pow(2*params["z"], -1, p) % p
    a4, a6 = models["z_quotient"]
    if (scale**4*a4 % p, scale**6*a6 % p) != models["w_root"]:
        raise ValueError("reciprocal scaling gives the wrong root model")


def certify(args):
    results = []
    for p, markings in MARKINGS.items():
        params = {"z": 261 % p, "w": 81*pow(29, -1, p) % p}
        if params["z"] * params["w"] % p != 729 % p:
            raise ValueError("reciprocal parameters disagree")
        models = {f"{source}_{name}": coefficients(p, z)
                  for source, z in params.items()
                  for name, coefficients in (("root", root_coefficients),
                                              ("quotient", quotient_coefficients))}
        check_transports(p, params, models)
        traces = elliptic_traces(args.rpc, p, models)
        for name, (a4, a6) in models.items():
            squares = {y*y % p for y in range(1, p)}
            character_values = [(x**3 + a4*x + a6) % p for x in range(p)]
            direct_trace = sum(1 if value not in squares else -1
                               for value in character_values if value)
            if direct_trace != traces[name]:
                raise ValueError(f"independent character census disagrees at p={p}, {name}")
        if len(set(traces.values())) != 1:
            raise ValueError(f"elliptic traces disagree at p={p}: {traces}")
        for source, parameter in params.items():
            a4, a6 = models[f"{source}_root"]
            order = p+1-traces[f"{source}_root"]
            if order % 7 or order % 49 == 0:
                raise ValueError(f"unexpected seven-primary order at p={p}: {order}")
            for sign in (1, -1):
                marking = sign*markings[source]
                if marking**2 % p != parameter:
                    raise ValueError(f"invalid marking {marking} at p={p}")
                t, f, discriminant, first, second = json.loads(run(
                    [args.gp, "-fq", str(HERE / "charts.gp")],
                    f"print(marking({p},{marking},[{a4},{a6}]))\n",
                ))
                results.append({
                    "p": p, "source": source, "parameter": parameter, "s": marking, "t": t,
                    "jacobian_bad_locus_cone_dimensions": jacobian_dimensions(args.singular, p, t),
                    "genus_two_f_coefficients_constant_first": f,
                    "f_discriminant": discriminant,
                    "root_a4_a6": [a4, a6],
                    "quotient_a4_a6": models[f"{source}_quotient"],
                    "rational_nonzero_two_torsion_x": [
                        x for x in range(p) if (x**3+a4*x+a6) % p == 0
                    ],
                    "trace": traces[f"{source}_root"], "order": order,
                    "classes": class_counts(p, traces[f"{source}_root"]),
                    "incidence_test_lines": [
                        {"permutation": permutation, "intersection_discriminant": witness[0],
                         "edge_point": witness[1]}
                        for permutation, witness in [
                            ([0, 2, 1, 4, 3, 5], first), ([0, 3, 1, 5, 2, 4], second)
                        ]
                    ],
                })
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rpc", type=Path, required=True)
    parser.add_argument("--singular", default="Singular")
    parser.add_argument("--gp", default="gp")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    args.rpc = args.rpc.resolve(strict=True)
    data = json.dumps(certify(args), indent=2, sort_keys=True) + "\n"
    if args.check:
        if data != (HERE / "certificate.json").read_text():
            raise ValueError("geometry certificate disagrees with replay")
    else:
        print(data, end="")


if __name__ == "__main__":
    main()
