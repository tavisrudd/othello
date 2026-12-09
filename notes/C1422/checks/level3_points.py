#!/usr/bin/env python3
"""C1422 link check 3: the level-three exceptional data of sym5-griffiths-level3 pushed to X_0(3).

Exact (sympy). Deterministic JSON on stdout.
Replay: taskset -c 0-2,4-14,16-23 uv run --no-project --with sympy python -I level3_points.py

sym5-griffiths-level3: X_0(9) Hauptmodul h, w = h^3 + 9h^2 + 27h on X_0(3), j = J_3(w);
Y: z^2 = P_8(h) (sibling-sign double cover), P_8 = (h^2+27) * sextic.
Here w is the pencil coordinate z = h_pencil^2 (C1421 dictionary: t_sym5 = z, J_3 = j_root).
"""
import json
import sympy as sp

h, w, j = sp.symbols("h w j")
P8 = (h ** 2 + 27) * (25 * h ** 6 + 4320 * h ** 5 + 670761 * h ** 4 + 6018624 * h ** 3
                      + 18110547 * h ** 2 + 3149280 * h + 492075)
wmap = h ** 3 + 9 * h ** 2 + 27 * h
J3 = (w + 27) * (w + 3) ** 3 / w
J1 = (w + 27) * (w + 243) ** 3 / w ** 3
out = {"schema": "c1422-level3-points-v1"}

R = sp.Poly(sp.resultant(P8, w - wmap, h), w)
fac = sp.factor_list(R.as_expr())
out["resultant_P8_with_w-map_factors"] = [[str(f), e] for f, e in fac[1]]
out["P8_factors_over_Q"] = [[str(f), e] for f, e in sp.factor_list(P8)[1]]

SPECIAL = {
    "w=0": w, "w=27": w - 27, "w=-27": w + 27, "w=-3 (Fermat)": w + 3,
    "w=-243 (Fermat Fricke)": w + 243, "w=5 (chordal)": w - 5,
    "w=729/5": 5 * w - 729, "Klein w^2-10w+729": w ** 2 - 10 * w + 729,
    "J3=1728": w ** 2 + 18 * w - 27, "J1=1728": w ** 2 - 486 * w - 19683,
}
gcds = {}
for fct, _ in fac[1]:
    gcds[str(fct)] = [k for k, g in SPECIAL.items() if sp.degree(sp.gcd(sp.Poly(fct, w), sp.Poly(g, w))) > 0]
out["resultant_factor_meets_special"] = gcds

# j-images of the non-(h^2+27) part: branch values of Y -> P^1_j (level3 says: irreducible cubic).
jvals = {}
for fct, _ in fac[1]:
    if sp.degree(fct, w) >= 2:
        for name, JJ in (("J3", J3), ("J1", J1)):
            Rj = sp.resultant(sp.numer(sp.together(j - JJ)), fct, w)
            jvals[f"{fct} via {name}"] = [[str(f), e] for f, e in sp.factor_list(Rj)[1]]
out["j_images"] = jvals

# The cubic factor is exactly the J_1-fibre of the chordal point z = 5 with z = 5 removed.
cub = [f for f, _ in fac[1] if sp.degree(f, w) == 3][0]
num = sp.Poly(sp.numer(sp.together(J1 - J1.subs(w, 5))), w)
q_, r_ = sp.div(num, sp.Poly(w - 5, w))
out["cubic == (numer(J1(w)-J1(5)))/(w-5) up to scalar"] = (
    r_.is_zero and sp.simplify(q_.as_expr() / cub).is_number)
out["w=-243: J3 value (CM -27)"] = str(J3.subs(w, -243))

# Special j-values on the pencil, for comparison with the branch values.
out["special_j"] = {
    "J3(5)": str(J3.subs(w, 5)), "J1(5)": str(J1.subs(w, 5)),
    "Klein": -32768, "Fermat/5A2 J3": 0, "CM -27": -12288000, "CM -12": 54000,
}
# Field of the sextic's w-roots versus the Klein and chordal fields.
for fct, _ in fac[1]:
    if sp.degree(fct, w) >= 2:
        out.setdefault("discriminants", {})[str(fct)] = str(sp.factorint(sp.discriminant(fct, w)))
print(json.dumps(out, sort_keys=True, indent=1, default=str))
