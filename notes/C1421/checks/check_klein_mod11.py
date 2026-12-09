#!/usr/bin/env python3
"""C1421 check 6 (exact over F_11 and F_13): the standard model x0^2 x1 + ... + x4^2 x0 of Klein's
cubic in characteristic 11.

Finds its F_11-rational singular points, the Hessian rank there, and the length of the singular
scheme V(dF/dx_i) in P^4 (Hilbert function of the Jacobian ideal from a grevlex Groebner basis).
p = 13 is the smooth control.

Replay: taskset -c 0-2,4-14,16-23 uv run --no-project --with sympy python -I check_klein_mod11.py
"""
import itertools
import json
import sympy as sp

x = sp.symbols("x0:5")
F = sum(x[i] ** 2 * x[(i + 1) % 5] for i in range(5))
grad = [sp.diff(F, v) for v in x]
gl = [sp.lambdify(x, e) for e in grad]
out = {"schema": "c1421-klein-mod11-v1"}
p = 11
pts = [q for q in itertools.product(range(p), repeat=5)
       if any(q) and next(v for v in q if v) == 1 and all(f(*q) % p == 0 for f in gl)]
H = sp.hessian(F, x)
out["F11_singular_points"] = [list(q) for q in pts]
out["hessian_rank_mod_11"] = [int(H.subs(dict(zip(x, q))).applyfunc(lambda c: c % p).rank(iszerofunc=lambda c: c % p == 0)) for q in pts]
for mod in (11, 13):
    G = sp.groebner(grad, *x, order="grevlex", modulus=mod)
    lms = [sp.Poly(e, *x, modulus=mod).monoms(order="grevlex")[0] for e in G.exprs]
    hf = []
    for d in range(5, 11):
        n = 0
        for m in itertools.combinations_with_replacement(range(5), d):
            e = [0] * 5
            for i in m:
                e[i] += 1
            if not any(all(e[k] >= l[k] for k in range(5)) for l in lms):
                n += 1
        hf.append(n)
    out[f"jacobian_ideal_hilbert_function_deg5to10_mod_{mod}"] = hf
print(json.dumps(out, sort_keys=True, indent=1))
