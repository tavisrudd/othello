"""Check the complete geometric domain of each of the 32 fixed-line sums."""
import hashlib
import json
from itertools import islice
from pathlib import Path
from runpy import run_path
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PAPER = ROOT / "papers/sym5-fano-selmer/verification"
sys.path[:0] = [str(PAPER), str(ROOT / "notes/C1331/k1-native")]

import numpy as np
from sage.all import GF

import adapter
from twist_fixed_lines import cubic_coefficients, descended_basis


def verify_domain(p, coeffs, binary, expected):
    # Four distinct projective zeros force the restricted binary cubic to vanish.
    terms = []
    for exponents, coefficient in coeffs:
        i, j, k = [i for i, e in enumerate(exponents) for _ in range(e)]
        terms.append((i, j, k, coefficient % p))
    packed = []
    lines = adapter.rational_lines(coeffs, p, binary)
    try:
        while batch := list(islice(lines, 4096)):
            data = np.array(batch, dtype=np.int64)
            a, b = data[:, :5], data[:, 5:]
            for point in (a, b, (a + b) % p, (a - b) % p):
                value = np.zeros(len(batch), dtype=np.int64)
                for i, j, k, coefficient in terms:
                    value += coefficient * point[:, i] * point[:, j] * point[:, k]
                if np.any(value % p):
                    raise ValueError("enumerated subspace is outside the cubic")
            packed.extend(bytes(row) for row in batch)
    finally:
        lines.close()
    if expected != len(packed) or len(set(packed)) != expected:
        raise ValueError("distinct line count differs from the Lefschetz count")
    digest = hashlib.sha256()
    for row in sorted(packed):
        digest.update(row)
    return {"count": expected, "rref_sha256": digest.hexdigest()}


def check(binary):
    _, triples = run_path(str(PAPER / "elliptic-factor.py"))["cubic_identity"]()
    checked = []
    for marking in json.loads((HERE / "geometry/certificate.json").read_text()):
        p = marking["p"]
        t = GF(p)(6) / (GF(p)(marking["s"]) - 1)
        classes = []
        for expected in marking["classes"]:
            g = tuple(expected["permutation"])
            _, basis = descended_basis(g, p)
            coeffs = cubic_coefficients(basis, t, triples)
            verified = verify_domain(p, coeffs, binary, expected["count"])
            classes.append({"permutation": list(g), **verified})
        checked.append({key: marking[key] for key in ("p", "s", "source")} | {"classes": classes})
    return checked


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as work:
        binary = Path(work) / "enumlines"
        subprocess.run(["cc", "-O3", str(ROOT / "notes/C1322/computational-audit/fixed-lines/enumlines.c"),
                        "-o", str(binary)], check=True)
        print(json.dumps(check(binary), indent=1, sort_keys=True))
