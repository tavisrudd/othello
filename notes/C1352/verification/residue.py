"""CM graph contraction modulo 7 via the two split markings at 97."""
from pathlib import Path
import json
import sys

sys.dont_write_bytecode = True
here = Path(__file__).resolve().parent
base = here.parents[2] / "papers/sym5-fano-selmer/verification"
sys.path.insert(0, str(base))
from sage.all import GF, EllipticCurve, PolynomialRing
from runpy import run_path
import k1_fixed_class as fixed
from rational_pair_97 import batched_lines
from twist_fixed_lines import coefficients
from detector_rows import reduce_equations

p, ell = 97, 7
F = GF(p)
z = F(27)
R, E = [EllipticCurve(F, ab) for ab in coefficients(z)]
var = PolynomialRing(F, "X").gen()
phi = R.isogeny(var-3*(z-5)*(z+27))
assert phi.codomain() == E and phi.degree() == 3
minimal = EllipticCurve(F, [-1815, -29282])
# The positive scale is 18 on the quotient Weierstrass equation.
scale = next(n for n in range(1, 300) if -27*22**2*54*270 == -1815*n**4)
assert -29282*scale**6 == 54*22**3*54*(27**2-486*27-19683)
def on_minimal(Q):
    if Q.is_zero():
        return minimal(0)
    x,y = Q.xy()
    return minimal(x/scale**2,y/scale**3)

def coords(Q):
    return None if Q.is_zero() else [int(v) for v in Q.xy()]

G = min((Q for Q in R.points() if Q.order()==ell), key=lambda Q: coords(Q))
order = int(R.cardinality())
assert order == 84 and E.cardinality()==order
# CRT idempotent = 1 mod 7 and zero mod 12.
project = int(next(k for k in range(0,order,order//ell) if k%ell==1))
dlog = {tuple(i*G):i for i in range(ell)}
logs = {tuple(map(int,Q)): dlog[tuple(project*Q)] * 4 % ell for Q in R.points()}
# Take twice every edge to kill triangle two-torsion, then undo it in logs.
from twist_fixed_lines import incidence_sum
from k1_fixed_class import edge_image as original_edge_image
import twist_fixed_lines
def doubled_sum(*args):
    result = incidence_sum(*args)
    return None if result is None else 2*result
twist_fixed_lines.incidence_sum = doubled_sum
fixed.edge_image = lambda *args: 2*original_edge_image(*args)
fixed.fixed_lines.PRIME=p
pencil = run_path(str(base/"elliptic-factor.py"))
original, triples = pencil["cubic_identity"]()
row = reduce_equations(p,ell)
weights = list(map(int,row["raw_to_unit_graph"]))
assert weights == [0,2,2,5,3]
out = []
for marking in [30,67]:
    s=F(marking)
    assert s*s==z
    pencil["check_smooth"](original,F,6/(s-1))
    classes=[fixed.fixed_class(g,p,s,1,triples,R,logs,batched_lines)
             for g in fixed.fixed_lines.class_representatives()[1:]]
    values=[r["logs"] for r in classes]
    u,v=values[0][0],values[0][2]
    a,b,w=[v0[0] for v0 in values[1:]]
    assert values==[[u,u,v,v,0],[a,0,0,0,0],[b,0,0,0,0],[w,w,w,0,0]]
    raw=[u,v,a,b,w]
    assert all(sum(i*j for i,j in zip(raw,rel))%ell==0 for rel in row["raw_relations"])
    log=8*sum(x*y for x,y in zip(weights,raw))%ell
    out.append(dict(mark=marking, classes=classes, raw=raw, root_log=log))
frob_point=on_minimal(9*phi(4*sum((r["root_log"]*G for r in out),R(0))))
# Frobenius has trace 14 and norm 97, hence equals 7 +/- 4 gamma.
cm_point=pow(16,-1,ell)*frob_point
P=minimal(F(209)/4,F(1089)/8)
gen7=project*P
assert gen7.order()==ell
residue=next(i for i in range(ell) if i*gen7==cm_point)
print(json.dumps(dict(markings=out, p=p, ell=ell, degree3_scale=scale, weights=weights,
                      root_generator=coords(G), coefficient_idempotent=project,
                      frobenius_point=coords(frob_point), cm_point=coords(cm_point),
                      projected_P=coords(gen7), coefficient_mod_7=residue),indent=2,sort_keys=True))
