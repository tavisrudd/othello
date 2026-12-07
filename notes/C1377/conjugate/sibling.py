"""C1377 conjugate markings: conditions (3) and (5) of a certificate at the candidate residues,
with the sibling condition by a direct point count over F_{p^2} (direct_sibling of
../depth1/scan.py) next to the closed form.  Standard library.  python3 sibling.py > sibling.json
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "depth1"))
from scan import Prime, direct_sibling  # noqa: E402

CASES = [(47, 29), (47, 40), (53, 2), (53, 35)]

out = {}
for p, w in CASES:
    K = Prime(p)
    a = K.a[w]
    cyc = K.cycle(w)
    out["%d,%d" % (p, w)] = {
        "p mod 3": p % 3, "p mod 7": p % 7, "p mod 12": p % 12,
        "w non-square": K.leg[w] == -1, "-3w square": K.leg[-3 * w % p] == 1,
        "u with w = -3u^2": [u for u in range(1, p) if (w + 3 * u * u) % p == 0],
        "trace": a, "#R": p + 1 - a, "traces with j=1728": sorted(K.t1728), "T": K.cond_T(a),
        "cycle": cyc, "cycle residues all non-square": all(K.leg[x] == -1 for x in cyc),
        "predecessor": cyc[-1], "sibling_sign_closed_form": K.sibling_sign(w),
        "direct": direct_sibling(K, w)}
json.dump(out, sys.stdout, indent=1, sort_keys=True)
sys.stdout.write("\n")
