"""Determine the Mordell–Weil group by descent with database lookup disabled."""
import json
from sage.all import EllipticCurve, QQ

if not __debug__:
    raise RuntimeError("Assertions required")
E = EllipticCurve(QQ, [-1815, -29282])
P = E(QQ(209)/4, QQ(1089)/8)
T = E(-22, 0)
assert E.conductor() == 4356 and E.j_invariant() == 54000
assert E.rank(proof=True, use_database=False, algorithm="mwrank_lib") == 1
assert set(E.torsion_points()) == {E(0), T}
G, = E.gens(proof=True, use_database=False, algorithm="mwrank_lib")
assert G in {P, -P, P + T, -P + T}
print(json.dumps(dict(rank=1, generator=list(map(str,P.xy())),
                      torsion_generator=list(map(int,T.xy())),
                      conductor=int(E.conductor()), j=int(E.j_invariant())),
                 indent=2, sort_keys=True))
