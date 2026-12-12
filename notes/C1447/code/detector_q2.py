"""C1447: q=2 checks of the nine-entry detector D (R -> 1, f_Sp, Phi_h -> 0) and of F_phi in Z_TI.
Replay: uv run --no-project --with python-flint==0.9.0 --with numpy python -I detector_q2.py"""
import sys, json
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from formcarry_h1 import build, equations, to_csr, csr_apply
F, G, omega, pts, pid, pairs, n, var, tlines = build(2)
def Qp(x): return sum(x[i]*x[i+3] for i in range(3)) % 2
def fv(f, x, y):
    vv = var(x, y); return 0 if vv is None else int(f[vv[0]])
def add(x,y): return tuple((a+b)%2 for a,b in zip(x,y))
f_ar = np.zeros(n, np.int64); R = np.zeros(n, np.int64)
for (a,b),col in pairs.items():
    x,y = pts[a],pts[b]
    f_ar[col] = (sum(x[i]*y[i+3]-x[i+3]*y[i] for i in range(3)) % 4)//2
    R[col] = (Qp(x)*Qp(y) + sum(x[i]*y[i+3] for i in range(3))) % 2
rng = np.random.default_rng(7)
def Phi():
    H = {v: tuple(int(t) for t in rng.integers(0,2,6)) for v in pts}
    f = np.zeros(n, np.int64)
    for (a,b),col in pairs.items():
        x,y = pts[a],pts[b]; f[col] = (omega(x,H[y]) + omega(H[x],y)) % 2
    return f
e = [tuple(1 if t==i else 0 for t in range(6)) for i in range(6)]
# u=e0,v=e3 hyperbolic; s=e1,t=e4 hyperbolic, perpendicular planes
def D(f):
    u,v,s,t = e[0],e[3],e[1],e[4]
    return sum(fv(f,x,y) for x in (u,v,add(u,v)) for y in (s,t,add(s,t))) % 2
out = {"D_R": D(R), "D_f_ar": D(f_ar), "D_Phi": [D(Phi()) for _ in range(5)]}
# F_phi in Z_TI and o = I phi
rows,_ = equations(2, G, omega, pts, var, tlines, "ti"); csr = to_csr(rows, n)
rows_e,_ = equations(2, G, omega, pts, var, tlines, "emb"); csr_e = to_csr(rows_e, n)
ok_ti, emb_iff_even = True, True
for _ in range(10):
    phi = {v: int(rng.integers(0,2)) for v in pts}
    f = np.zeros(n, np.int64)
    for (a,b),col in pairs.items():
        x,y = pts[a],pts[b]; f[col] = (Qp(x)*phi[y] + phi[x]*Qp(y)) % 2
    ok_ti &= not csr_apply(csr, f, 2).any()
out["F_phi_in_Z_TI_10_random"] = bool(ok_ti)
print(json.dumps(out))
