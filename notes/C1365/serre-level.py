#!/usr/bin/env python3
"""Finite inputs for the 3-adic image of E_w, w=-729/11."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import subprocess
import tempfile


def certificate(native=None):
    primes = (7, 13)
    traces = {}
    if native:
        with tempfile.TemporaryDirectory() as temp:
            prime_file = Path(temp) / "primes"
            prime_file.write_text("7\n13\n")
            output = subprocess.check_output(
                [native, "symmetric-power-l", "ap", "--curve", "0,-1,0,3,1",
                 "--primes", prime_file, "--verify"], text=True)
        traces = dict(tuple(map(int, row.split())) for row in output.splitlines())

    w = Fraction(-729, 11)
    scale = Fraction(1512, 11)
    a = -27 * (w-5)**2 * (w+27) * (w+243)
    b = 54 * (w-5)**3 * (w+27) * (w*w-486*w-19683)
    assert (a, b) == (Fraction(8, 3)*scale**4, Fraction(52, 27)*scale**6)
    rows = []
    for p in primes:
        counts = [sum((y*y-x**3+x*x-3*x-1) % p == 0 for y in range(p))
                  for x in range(p)]
        trace = p - sum(counts)
        if native:
            assert trace == traces[p]
        roots = [x for x in range(p)
                 if (3*x**4-4*x**3+18*x*x+12*x-13) % p == 0]
        rows.append(dict(p=p, trace=trace, affine_counts=counts,
                         division_roots=roots, discriminant=trace**2-4*p))
    assert [(r["trace"], r["discriminant"]) for r in rows] == [(-2, -24), (-4, -36)]
    assert rows[1]["division_roots"] == [0, 5, 6, 12]
    # Arithmetic Frobenius at 13 acts as I on all 3-torsion.
    trace, p = rows[1]["trace"], rows[1]["p"]
    assert (trace-2) % 3 == (p+1-trace) % 9 == 0
    layer = dict(trace=(trace-2)//3, determinant=(p+1-trace)//9)
    assert (layer["trace"]**2-4*layer["determinant"]) % 3 == 2
    return dict(model=[0,-1,0,3,1], parameter=str(w), scale=str(scale), rows=rows,
                frobenius_minus_identity_over_three=layer)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--native", metavar="ERGODIS_TOOLS")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = json.dumps(certificate(args.native), indent=2, sort_keys=True) + "\n"
    if args.check:
        if result != Path(__file__).with_suffix(".json").read_text():
            raise SystemExit("Serre-level certificate mismatch")
        print("Serre-level certificate verified")
    else:
        print(result, end="")
