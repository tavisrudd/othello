"""Family-frame Green transport; no local frames, periods, or L-values.

Replay from repository root:
  timeout 890s uv run -q --with python-flint==0.9.0 python notes/C1370/green.py --t 6 --output notes/C1370/t6/green.json

Uses the C1354 certified Cauchy-majorant integrators unchanged. Two homotopic
routes check continuation consistency, not independence of the integrator.
Raw potentials are for Xi; projected half-Ceresa units divide these by four
(and the reciprocal diagonal subsequently acquires isogeny degree 64).
CPU/address-space bounds are imposed before importing numerical dependencies.
"""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import resource
import sys

resource.setrlimit(resource.RLIMIT_CPU, (840, 840))
resource.setrlimit(resource.RLIMIT_AS, (3 * 1024**3, 3 * 1024**3))
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "notes/C1354"
sys.path[:0] = [str(SRC / "stage2a"), str(SRC / "stage2d/transport")]
# Import first to keep its global precision changes from occurring mid-run.
import kernel_certificate as kc
import transport as T
import mixed as M
from flint import acb, arb, ctx


def ball(x):
    def dyadic(y):
        m, e = y.man_exp()
        return str(Fraction(int(m)) * Fraction(2) ** int(e))
    assert x.is_finite()
    return {"display": x.str(65), "lower": dyadic(x.lower()),
            "upper": dyadic(x.upper())}


def compute(t):
    assert t > 1
    a = (2 * t*t + 5) / (t*t - 1)
    ap = -3-a
    cv = lambda x: acb(arb(x.numerator) / x.denominator)
    av = cv(a)
    sA = (av - 2).sqrt()
    sB = acb(0, (cv(2-ap).real).sqrt())
    Y0, _, _ = T.initial_Y0()
    s1 = acb(2)/5
    gauge, Y1, v1, vr1, J1, residual = T.first_segment(Y0, s1, 1.5)
    start = (s1, Y1, v1, J1, gauge)
    diag = {}
    for name, routes in {
        "AA": [[sA], [acb(arb(4)/5, arb(2)/5), sA+acb(0,arb(2)/5), sA]],
        "BprimeBprime": [[acb(arb(8)/5), acb(arb(8)/5, sB.imag), sB],
                          [acb(arb(8)/5), acb(arb(8)/5, -sB.imag), -sB]],
    }.items():
        vals = []
        for route in routes:
            s,Y,v,J,steps = T.run_path(start, route, 0.2)
            P, ims = T.endpoint_value(s,Y,v,J,gauge)
            vals.append(P)
            diag.setdefault(name, []).append({"potential_Xi":ball(P),
                "imaginary_real_lift_residual":ball(arb(ims)), "steps":steps})
        assert vals[0].overlaps(vals[1]), (name, vals)
    # Same upper-half-plane orientation and first isogeny choice as C1354.
    sCM = acb(0,(arb(7)/2).sqrt())
    s,Y,v,J,_ = T.run_path(start,[acb(1),acb(1,sCM.imag),sCM],0.2)
    Ya = [[Y[0][j]/s for j in range(2)], [Y[1][j]*s for j in range(2)]]
    va = list(v)
    state = (acb(-3)/2,Ya,va,Ya,va,acb(0),M.Tmat(((1,0),(0,1))))
    probe = M.run_pair(state,[acb(-1.5,0.3)])
    cands = M.find_isogeny(probe[1],probe[3])
    assert cands
    matrix,_ = cands[0]
    ya,yb = probe[1],probe[3]
    kap = (matrix[0][0]*yb[0][0]+matrix[1][0]*yb[0][1])/ya[0][0]
    relation = kap*ya[0][1]-(matrix[0][1]*yb[0][0]+matrix[1][1]*yb[0][1])
    assert relation.contains(0)
    state = (*state[:6],M.Tmat(matrix))
    L0,e0 = M.Lmixed(state)
    vals=[]
    mixed=[]
    for route in [[acb(-1.5,1.5),av+acb(0,1.5),av],
                  [acb(-1.5,0.7),acb(0,0.7),av+acb(0,0.7),av]]:
        end = M.run_pair(state,route)
        L1,e1 = M.Lmixed(end)
        P = -2*T.PI*(L1-L0+end[5]).imag
        vals.append(P)
        mixed.append({"potential_Xi":ball(P),
                      "imaginary_real_lift_residual":ball(arb(max(e0,e1)))})
    assert vals[0].overlaps(vals[1])
    inputs={}
    for rel in ["stage2a/kernel_certificate.py", "stage2d/transport/transport.py", "stage2d/transport/mixed.py"]:
        data=(SRC/rel).read_bytes()
        inputs["notes/C1354/"+rel]={"sha256":hashlib.sha256(data).hexdigest(),"bytes":len(data)}
    return {"schema":1,"t":str(t),"a":str(a),"a_partner":str(ap),
            "units":"raw full-difference Xi family-frame potentials; no local correction",
            "trusted_boundary":"C1354 family source, anchors, isogeny identification and Cauchy majorants",
            "controls":"two continuation routes per pairing; same arithmetic implementation",
            "precision_bits":ctx.prec,"Taylor_order":T.N,"inputs":inputs,
            "isogeny_matrix":matrix,"isogeny_relation_residual":{
                "real":ball(relation.real),"imag":ball(relation.imag)},
            "diagonal":diag,"mixed":mixed}


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--t",required=True,type=Fraction)
    p.add_argument("--output",required=True,type=Path)
    args=p.parse_args()
    output=compute(args.t)
    args.output.write_text(json.dumps(output,sort_keys=True,indent=2)+"\n")
    print("Green transport complete; all route enclosures overlap.")
