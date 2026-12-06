#!/usr/bin/env python3
"""C1376 (b): what the companion's descent says about Lambda_23(cl B).

    python3 -s k2_forcing.py ~/src/math-papers/sym5-fano-selmer/verification/k2_compare.json

Reads the unit rows nu_p (coordinates of the local Kummer classes of the two kernel units, K2 of
the Selmer paper) and the graph rows at 23, 97, 653.  Pure F_7 arithmetic, no Ergodis needed.
(1) Using ONLY the graph rows at 97 and 653, solve for the coordinates of cl(A), cl(B) in the
    dual of the unit plane and predict the graph row at 23.
(2) Projective version, free of every per-prime normalization: Lambda_97(cl B) = 0 fixes the
    line of B; Lambda_23(cl B) != 0 iff nu_23 is not proportional to nu_97.
(3) Frequency of zeros in the predicted rows of the certificate.
"""
import hashlib
import json
import sys

raw = open(sys.argv[1], "rb").read()
d = json.loads(raw)
nu = {int(p): v["nu_kernel"] for p, v in d["rows"].items()}
gr = {int(p): v["graph_AB"] for p, v in d["rows"].items()}
inv = lambda a: pow(a % 7, -1, 7)


def solve(col):
    (a, b), (c, e) = nu[97], nu[653]
    det = (a * e - b * c) % 7
    y1, y2 = gr[97][col], gr[653][col]
    return [((y1 * e - b * y2) * inv(det)) % 7, ((a * y2 - c * y1) * inv(det)) % 7]


A, B = solve(0), solve(1)
dot = lambda u, v: (u[0] * v[0] + u[1] * v[1]) % 7
pred = d["predicted_graph_rows"]
out = {
    "input_sha256": hashlib.sha256(raw).hexdigest(),
    "unit_rows": nu, "graph_rows": gr,
    "A_from_97_653": A, "B_from_97_653": B,
    "predicted_row_23_from_97_653": [dot(A, nu[23]), dot(B, nu[23])],
    "observed_row_23": gr[23],
    "nu23_wedge_nu97": (nu[23][0] * nu[97][1] - nu[23][1] * nu[97][0]) % 7,
    "predicted_rows_count": len(pred),
    "primes_with_A_zero": sorted(int(p) for p, v in pred.items() if v[0] == 0),
    "primes_with_B_zero": sorted(int(p) for p, v in pred.items() if v[1] == 0),
}
print(json.dumps(out, indent=1, sort_keys=True))
