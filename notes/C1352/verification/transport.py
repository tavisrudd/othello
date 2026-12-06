"""Enclose the level-one coordinate in the type-II zero-regular gauge."""
from pathlib import Path
import sys
import json
from math import gcd
from contextlib import redirect_stdout
from io import StringIO
sys.dont_write_bytecode = True
root = Path(__file__).resolve().parents[2] / "C1341"
sys.path.insert(0,str(root / "stage-b-cusp-anchor"))
from flint import acb, acb_mat, arb, ctx
from direct_ball import path, equianharmonic, gauge, I, evaluate_columns
from periods import candidate, hodge_columns
from chen import integrate_chen_path

order = 310
ctx.dps = max(180,order)
ctx.cap = order
coef = candidate()
with redirect_stdout(StringIO()):
    cusp = gauge(coef)
r = acb((7-arb(27).sqrt())**(arb(1)/6))
cp, cv, _, n = path([acb(0),r],equianharmonic(),[acb(0)]*6,cusp,
                       order,4,0.008)
g = [f(r)/(r**5*(2*arb.pi()*I)**3) for f in cusp[-1]]
cols = evaluate_columns(*cp[0],*cp[1])
v = [x-sum(y*c[j] for y,c in zip(g,cols)) for j,x in enumerate(cv)]
periods = [[x/r for x in cp[0]],[x*r for x in cp[1]]]
target = I*arb(27).sqrt()
poles = [sgn*acb(x) for x in [arb(5).sqrt(),27/arb(5).sqrt(),arb(27).sqrt()] for sgn in [1,-1]]
ps,vs,_,steps = integrate_chen_path([acb(7), acb(7,3),target],periods,
                         [v,[acb(0)]*6],poles,coef,order,certify=True)
p,q = ps[0]
hodge = acb_mat(hodge_columns(p,q)).transpose()
c = hodge.solve(acb_mat([[x] for x in vs[0]]))
d = p*q.conjugate()-q*p.conjugate()
scale = -arb(32)*18/1000
Z = -arb(6)/5*c[3,0]*d**3*scale
real_period = -p.real*scale
imag_period = -q.imag*scale
# Weierstrass reduction of the positive-y branch to an incomplete elliptic integral.
e1, e2, e3 = 11+22*arb(3).sqrt(), arb(-22), 11-22*arb(3).sqrt()
m = (e2-e3)/(e1-e3)
s = ((e1-e3)/(arb(209)/4-e3)).sqrt()
K = acb(m).elliptic_k().real
F = acb.elliptic_rf(1-s*s,1-m*s*s,1).real*s
rp = 1 - F/(2*K)
assert (real_period-4*K/(e1-e3).sqrt()).contains(0)
w = Z.real/(4*K/(e1-e3).sqrt())
im = Z.imag/imag_period
err = w+216*rp+6588
# If n is nonzero and |n| <= M, this reduced approximant gives ||n r_P|| > 1/(2q0).
a0 = 508568758111283346293811182845026563072099
q0 = 900308373057102842952833031563591766660520
D = 960*6*84
m_limit = json.loads(Path(__file__).with_name("height-bound.json").read_text())["multiplier_abs_lt"]
M = 2*D*(m_limit+216)
assert gcd(a0,q0)==1 and q0 > 2*M
assert 2*M*abs(q0*rp-a0) < 1
assert 4*D*q0*abs(err) < 1
assert abs(im-3996) < arb("1e-52")
print(json.dumps({"separation_q":q0,"separation_a":a0,"coefficient_bound":M,"clearing_multiple":D,
                  "order":order, "cusp_steps":n, "regular_steps":steps,
                  "real_log_ratio":w.str(68), "imag_log_ratio":im.str(68),
                  "generator_ratio":rp.str(150), "real_residual":err.str(20),
                  "imag_residual":(im-3996).str(20)},sort_keys=True,indent=2))
