"""C1377 conjugate markings: cheap conjugate certificates for the family t = -3 u^2.

Standard library; canonical JSON.   python3 family.py > family.json
A "cheap conjugate certificate" (p, w): p = 2 mod 3, p != 7, p != +-1 mod 7, w a non-square
residue with the scalar conditions of candidates.py, condition (T), w on a cycle of f, sibling
sign -1 at the step into w, and 7 | #R_w(F_p).  NOT included: smoothness of the cubic,
separability of Phi_s, and the nonvanishing N != 0 (these are computed by conj.py only at
47 and 53).  For u = 1..40 the primes p <= BOUND are listed at which the residue of -3u^2
lies on the cycle of a cheap conjugate certificate.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "depth1"))
from scan import Prime, primes  # noqa: E402
from candidates import scalars_ok  # noqa: E402

BOUND = 600
out = {"bound": BOUND, "per_prime": {}, "family": {}}
covered = {}
for p in primes(5, BOUND):
    if p == 7 or p % 3 != 2 or p % 7 in (1, 6):
        continue
    K = Prime(p)
    ws = []
    for w in range(1, p):
        if K.leg[w] != -1 or w * (w + 27) * (w - 5) % p == 0 or w == 1:
            continue
        a = K.a[w]
        if (K.cond_T(a) and (p + 1 - a) % 7 == 0 and scalars_ok(K, w) and K.cycle(w) is not None
                and K.sibling_sign(w) == -1):
            ws.append(w)
    if ws:
        out["per_prime"][str(p)] = ws
        covered[p] = set(x for w in ws for x in K.cycle(w))
out["primes_with_a_cheap_conjugate_certificate"] = len(covered)
for u in range(1, 41):
    out["family"][str(u)] = [p for p in sorted(covered) if (-3 * u * u) % p in covered[p]]
out["members_without_any"] = [u for u in range(1, 41) if not out["family"][str(u)]]
json.dump(out, sys.stdout, indent=1, sort_keys=True)
sys.stdout.write("\n")
