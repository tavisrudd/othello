"""Registered t=5/9 direct Green continuation, with oriented isogeny check.

Replay from repository root:
timeout 840s uv run -q --with python-flint==0.9.0 python notes/C1370/t5-9/green.py --output notes/C1370/t5-9/green.json

No reciprocal swapping of family frames is used. The upper a-plane paths
lift from t=-i to t=+5/9; E5's oriented forward isogeny has multiplier
-2/t=-18/5. Its dual pushes the reciprocal cycle to the target.
Raw potentials are full-difference Xi units, before frames and isogeny
degree64. Two routes check continuation, using the same Cauchy bounds.
"""
import argparse
import hashlib
import json
from pathlib import Path
import signal
import sys

signal.alarm(840)
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
import green as G  # imposes 840s CPU/3GiB address-space caps before flint

T,M=G.T,G.M
acb,arb=G.acb,G.arb
ball=G.ball


def compute():
    a=-acb(65)/8
    sA=acb(0,arb(9)/(2*arb(2).sqrt()))
    sB=acb(arb(5)/(2*arb(2).sqrt()))
    Y0,_,_=T.initial_Y0()
    s1=acb(2)/5
    gauge,Y1,v1,vr1,J1,_=T.first_segment(Y0,s1,1.5)
    start=(s1,Y1,v1,J1,gauge)
    diagonal={}
    for name,routes in {
        'AA':[[acb(arb(8)/5),acb(arb(8)/5,sA.imag),sA],
              [acb(arb(8)/5),acb(arb(8)/5,-sA.imag),-sA]],
        'BprimeBprime':[[sB],
              [acb(arb(4)/5,arb(2)/5),sB+acb(0,arb(2)/5),sB]],
    }.items():
        vals=[]
        diagonal[name]=[]
        for route in routes:
            s,Y,v,J,steps=T.run_path(start,route,0.2)
            P,residual=T.endpoint_value(s,Y,v,J,gauge)
            vals.append(P)
            diagonal[name].append({'potential_Xi':ball(P),
                'imaginary_real_lift_residual':ball(arb(residual)),
                'steps':steps})
        assert vals[0].overlaps(vals[1]),name
    sCM=acb(0,(arb(7)/2).sqrt())
    s,Y,v,J,_=T.run_path(start,[acb(1),acb(1,sCM.imag),sCM],0.2)
    Ya=[[Y[0][j]/s for j in range(2)],[Y[1][j]*s for j in range(2)]]
    va=list(v)
    matrix=((0,1),(-4,0))
    state=(acb(-3)/2,Ya,va,Ya,va,acb(0),M.Tmat(matrix))
    L0,e0=M.Lmixed(state)
    mixed=[]
    vals=[]
    for h in (arb(3)/2,arb(7)/10):
        end=M.run_pair(state,[acb(-arb(3)/2,h),a+acb(0,h),a])
        L1,e1=M.Lmixed(end)
        P=-2*T.PI*(L1-L0+end[5]).imag
        vals.append(P)
        ya,yb=end[1],end[3]
        kap=(matrix[0][0]*yb[0][0]+matrix[1][0]*yb[0][1])/ya[0][0]
        expected=-acb(18)/5
        residuals=[expected*ya[0][j]-(matrix[0][j]*yb[0][0]+matrix[1][j]*yb[0][1])
                   for j in range(2)]
        assert all(z.contains(0) for z in residuals)
        assert (kap-expected).contains(0)
        assert abs(kap-expected).abs_upper()<arb('1e-40')
        mixed.append({'potential_Xi':ball(P),
            'imaginary_real_lift_residual':ball(arb(max(e0,e1))),
            'upper_path_height':str(h),
            'forward_multiplier':{'real':ball(kap.real),'imag':ball(kap.imag)},
            'forward_multiplier_exact':'-18/5',
            'period_relation_residuals':[{'real':ball(z.real),'imag':ball(z.imag)}
                                         for z in residuals]})
    assert vals[0].overlaps(vals[1])
    inputs={}
    paths=[G.ROOT/'notes/C1370/green.py']+[G.SRC/r for r in (
        'stage2a/kernel_certificate.py','stage2d/transport/transport.py',
        'stage2d/transport/mixed.py')]
    for path in paths:
        data=path.read_bytes()
        inputs[str(path.relative_to(G.ROOT))]={'sha256':hashlib.sha256(data).hexdigest(),
                                               'bytes':len(data)}
    return {'schema':1,'t':'5/9','a':'-65/8','a_partner':'41/8',
        'units':'raw full-difference Xi family-frame potentials; no local correction',
        'trusted_boundary':'C1354 family source, anchors, E5 oriented isogeny and Cauchy majorants',
        'controls':'two continuation routes per pairing; same arithmetic implementation',
        'precision_bits':G.ctx.prec,'Taylor_order':T.N,'inputs':inputs,
        'isogeny_matrix':matrix,'direct_negative_a_continuation':True,
        'algebraic_square_root':'-45/8','diagonal':diagonal,'mixed':mixed}


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--output',required=True,type=Path)
    args=p.parse_args()
    data=compute()
    args.output.write_text(json.dumps(data,sort_keys=True,indent=2)+'\n')
    print('Direct negative-a Green transport complete; route and orientation checks passed.')
