#!/usr/bin/env python3
"""Replay the bounded rational-fibre scan from the Othello repository root."""

import argparse
import hashlib
import json
import subprocess
import tempfile
from fractions import Fraction
from pathlib import Path


SCAN = Path("notes/C1349/scan")
HEIGHT = 256
PRIMES = (7, 13, 17, 23)


def run(command, data=None):
    result = subprocess.run(
        command, input=data, text=True, capture_output=True, check=True
    )
    if result.stderr:
        raise RuntimeError(result.stderr)
    return result.stdout


def assert_equal(actual, expected):
    if actual != expected:
        raise RuntimeError(f"expected {expected}, got {actual}")


def scan(gp):
    raw = run([gp, "-fq", str(SCAN / "fibres.gp")])
    rows = {}
    orbits = {}
    conductors = {}
    j_parameters = {}
    for line in raw.splitlines():
        u, z, n, n5, sign, model, j, factors, kodaira = line.split("\t")
        u = Fraction(u)
        if u in rows or not (0 < u and max(u.numerator, u.denominator) <= HEIGHT):
            raise RuntimeError(f"unexpected parameter {u}")
        row = {
            "u": str(u),
            "z": z,
            "N": int(n),
            "N5": int(n5),
            "epsilon5": int(sign),
            "model": json.loads(model),
            "j": j,
            "elliptic_conductor_factors_gp": factors,
            "kodaira_codes_gp": json.loads(kodaira),
        }
        if row["epsilon5"] not in (-1, 1) or row["N5"] <= 0:
            raise RuntimeError(f"incomplete symmetric-fifth data at {u}")
        if Fraction(j).denominator == 1:
            raise RuntimeError(f"integral j needs a separate CM check at {u}")
        assert_equal(Fraction(z), (5 * u * u - 729) / (u * u - 5))
        assert_equal(u, j_parameters.setdefault(j, u))
        orbit = min(u, 27 / u)
        previous = orbits.setdefault(orbit, row)
        for key in ("N", "N5", "epsilon5"):
            assert_equal(row[key], previous[key])
        assert_equal(orbit, conductors.setdefault(row["N"], orbit))
        rows[u] = row
    expected = {
        Fraction(a, b)
        for a in range(1, HEIGHT + 1)
        for b in range(1, HEIGHT + 1)
    }
    assert_equal(set(rows), expected)
    assert_equal(rows[Fraction(7)]["model"], [0, -1, 0, -77, 289])
    assert_equal(rows[Fraction(7)]["N"], 176)
    assert_equal(rows[Fraction(7)]["N5"], 659664896)
    ranked = sorted(orbits, key=lambda u: (orbits[u]["N5"], u))
    shortlist = []
    for u in ranked[:8]:
        first, second = rows[u], rows[27 / u]
        shortlist.append([first, second])
    return raw, rows, orbits, shortlist


def prime_controls(gp, ergodis_rlib, shortlist):
    rows = [row for pair in shortlist for row in pair]
    models = "".join(" ".join(map(str, row["model"])) + "\n" for row in rows)
    gp_primes = str(list(PRIMES))
    gp_commands = "\n".join(
        f'print(apply(p->ellap(ellinit({row["model"]}),p),{gp_primes}));'
        for row in rows
    )
    pari = [json.loads(line) for line in run([gp, "-fq"], gp_commands).splitlines()]
    with tempfile.TemporaryDirectory() as directory:
        executable = str(Path(directory) / "prime-control")
        run([
            "rustc", "--edition=2024", "-C", "panic=abort",
            "-L", f"dependency={ergodis_rlib.parent}",
            "--extern", f"ergodis={ergodis_rlib}",
            str(SCAN / "prime-control.rs"), "-o", executable,
        ])
        ergodis = [
            [int(value) for value in line.split()]
            for line in run([executable], models).splitlines()
        ]
    assert_equal(ergodis, pari)
    for index, row in enumerate(rows):
        row["a_p"] = ergodis[index]
        print_data = f'print(ellisomat(ellinit({row["model"]}),,1)[2]);\n'
        degrees = run([gp, "-fq"], print_data).strip()
        assert_equal(degrees, "[1, 3; 3, 1]")
        row["isogeny_degree_matrix_gp"] = degrees
    for first, second in shortlist:
        assert_equal(first["a_p"], second["a_p"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", default="gp")
    parser.add_argument("--ergodis-rlib", required=True, type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    raw, rows, orbits, shortlist = scan(args.gp)
    prime_controls(args.gp, args.ergodis_rlib.resolve(), shortlist)
    certificate = {
        "height_bound": HEIGHT,
        "positive_regular_parameters": len(rows),
        "fricke_orbits_and_distinct_elliptic_conductors": len(orbits),
        "full_gp_stream_bytes": len(raw.encode()),
        "full_gp_stream_sha256": hashlib.sha256(raw.encode()).hexdigest(),
        "all_j_nonintegral": True,
        "all_j_distinct": True,
        "trace_primes": PRIMES,
        "shortlist_by_symmetric_fifth_conductor": shortlist,
    }
    encoded = json.dumps(certificate, indent=2, sort_keys=True) + "\n"
    target = SCAN / "certificate.json"
    if args.check:
        assert_equal(encoded, target.read_text())
    else:
        target.write_text(encoded)


if __name__ == "__main__":
    main()
