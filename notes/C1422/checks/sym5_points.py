#!/usr/bin/env python3
"""C1422 link check 2: Sym^5 base parameters and detector residues located on the pencil.

Exact (sympy). Deterministic JSON on stdout.
Replay: taskset -c 0-2,4-14,16-23 uv run --no-project --with sympy python -I sym5_points.py

Dictionary (C1421): member h*s + 3c, z = h^2 (= t of the sym5-griffiths papers),
j_root(z) = (z+27)(z+3)^3/z  (= J_3), j_quot(z) = (z+27)(z+243)^3/z^3 (= J_1), Fricke z -> 729/z.
sym5-fano-family base parameter u: z = (5u^2-729)/(u^2-5)  (from z-5 = -704/(u^2-5)).
"""
import json
import sympy as sp

z, w, u = sp.symbols("z w u")
jr = (z + 27) * (z + 3) ** 3 / z
jq = (z + 27) * (z + 243) ** 3 / z ** 3
out = {"schema": "c1422-sym5-points-v1"}

# Special points of X_0(3) in z, as polynomials (roots).
SPECIAL = {
    "cusp z=0 (conference cubic c)": z,
    "Fricke fixed z=27 (CM -12)": z - 27,
    "Fricke fixed / five-A2 z=-27": z + 27,
    "Fermat z=-3": z + 3,
    "Fermat Fricke image z=-243": z + 243,
    "chordal z=5": z - 5,
    "chordal Fricke image z=729/5": 5 * z - 729,
    "Klein pair z^2-10z+729": z ** 2 - 10 * z + 729,
    "j_root=1728: z^2+18z-27": z ** 2 + 18 * z - 27,
    "j_quot=1728: z^2-486z-19683": z ** 2 - 486 * z - 19683,
}
assert sp.factor(sp.together(jr - 1728)) == sp.factor((z ** 2 + 18 * z - 27) ** 2 / z)
assert sp.factor(sp.together(jq - 1728)) == sp.factor((z ** 2 - 486 * z - 19683) ** 2 / z ** 3)

# Rational CM points: z in Q with j_root or j_quot a class-number-one CM j-invariant.
CMJ = {-3: 0, -4: 1728, -7: -3375, -8: 8000, -11: -32768, -12: 54000, -16: 287496,
       -19: -884736, -27: -12288000, -28: 16581375, -43: -884736000, -67: -147197952000,
       -163: -262537412640768000}
cm_rational = []
for D, jv in CMJ.items():
    for name, jj in (("root", jr), ("quot", jq)):
        num = sp.Poly(sp.numer(sp.together(jj - jv)), z)
        for rt in sp.roots(num, filter="Q"):
            cm_rational.append([str(rt), name, D])
out["rational_CM_points_z"] = sorted(cm_rational, key=lambda e: (e[2], e[1]))

# Base parameters from the papers.
fam = (5 * u ** 2 - 729) / (u ** 2 - 5)
BASE = {
    "176c2 fibre (sym5-fano-selmer/-family, u=7)": fam.subs(u, 7),
    "176c2 Fricke partner w=-729/11 (all-depth H1)": sp.Rational(-729, 11),
    "second fibre u=3/2 (sym5-fano-second-fibre)": fam.subs(u, sp.Rational(3, 2)),
    "second fibre Fricke partner": 729 / fam.subs(u, sp.Rational(3, 2)),
    "density lift t0=-1323 of (47,40)": sp.Integer(-1323),
}
base = {}
for name, zv in BASE.items():
    zv = sp.nsimplify(zv)
    rec = {"z": str(zv), "j_root": str(jr.subs(z, zv)), "j_quot": str(jq.subs(z, zv)),
           "z_square_in_Q (markings h rational)": bool(sp.sqrt(zv).is_rational),
           "-3z square (z in -3Q^2)": bool(sp.sqrt(-3 * zv).is_rational),
           "hits_special": [k for k, f in SPECIAL.items() if f.subs(z, zv) == 0],
           "CM": [e for e in cm_rational if sp.Rational(e[0]) == zv]}
    base[name] = rec
out["base_parameters"] = base

# fano-family's u-line: branch points and Fricke action.
u2 = sp.solve(sp.Eq(z, fam), u ** 2)
out["fano_family_u2_of_z"] = str(sp.factor(u2[0])) if u2 else None
out["fano_family_u_line"] = {
    "u=0": str(fam.subs(u, 0)), "u=oo": str(sp.limit(fam, u, sp.oo)),
    "u^2=5": "z=oo", "u^2=27": str(sp.simplify(fam.subs(u, sp.sqrt(27)))),
    "Fricke: u->27/u gives 729/z": sp.simplify(fam.subs(u, 27 / u) * fam - 729) == 0,
}

# The d=3 family j = 1728 - 3 v^2 is the ray z = -3 w^2 (h in sqrt(-3) Q, t = 3/h in sqrt(-3) Q).
vw = 3 * w ** 3 - 18 * w - 9 / w
assert sp.simplify(jr.subs(z, -3 * w ** 2) - (1728 - 3 * vw ** 2)) == 0
out["d3_ray"] = {
    "identity": "j_root(-3w^2) = 1728 - 3 v^2, v = 3w^3 - 18w - 9/w",
    "w=1 (Fermat z=-3)": str(vw.subs(w, 1)),
    "w=3 (five-A2 z=-27)": str(vw.subs(w, 3)),
    "w=9 (Fermat Fricke image z=-243)": str(vw.subs(w, 9)),
    "w=21 (t0=-1323)": str(vw.subs(w, 21)),
    "Fricke maps ray to itself: 729/(-3w^2) = -3(9/w)^2": True,
}
# general d: j_root - 1728 in -d Q^2  <=>  z in -d Q^2 (z^2+18z-27 != 0)

# Modular checks at the detector primes.
def roots_mod(poly, p):
    return sorted(int(r) for r in range(p) if sp.Poly(poly, z).eval(r) % p == 0)


def sq(a, p):
    a %= p
    return a == 0 or pow(a, (p - 1) // 2, p) == 1


CERT = {23: {"residue": 9, "cycle": [9, 1, 13], "fricke": [12, 16, 3], "j_residues": [12, 15, 21]},
        47: {"residue": 40, "cycle": [40, 33, 43, 29, 31, 23]}}
modp = {}
for p, d in CERT.items():
    spec = {k: roots_mod(f, p) for k, f in SPECIAL.items()}
    allspec = {r for v in spec.values() for r in v}
    cyc = d["cycle"]
    rec = {
        "special_roots_mod_p": spec,
        "cycle_hits_special": sorted(set(cyc) & allspec),
        "fricke_partners_729/x": [(729 * pow(x, -1, p)) % p for x in cyc],
        "fricke_partners_hit_special": sorted({(729 * pow(x, -1, p)) % p for x in cyc} & allspec),
        "cycle_square_classes": {x: sq(x, p) for x in cyc},
        "j_root_of_cycle": sorted({int((x + 27) * (x + 3) ** 3 * pow(x, -1, p) % p) for x in cyc}),
        "cycle_x_with_J3(x)=J1(5) (sibling-sign factor J-J1(5) vanishes)": [
            x for x in cyc
            if (x + 27) * (x + 3) ** 3 * pow(x, -1, p) % p
            == 2 ** 14 * 31 ** 3 * pow(125, -1, p) % p],
        "minus3_is_square": sq(-3, p),
        "five_is_square": sq(5, p),
        "minus11_is_square": sq(-11, p),
        "base_params_mod_p": {k: (int(sp.Rational(v["z"]).p * pow(int(sp.Rational(v["z"]).q), -1, p)) % p)
                              for k, v in base.items()},
    }
    if p == 47:
        vs = [2, 12, 14, 15, 17, 22]
        rec["j_1728-3v^2_residues"] = sorted({(1728 - 3 * v * v) % p for v in vs})
        # z with j_root(z) in these residues and -3z square
        rec["t0_mod_47"] = (-1323) % 47
    modp[str(p)] = rec
out["detector_primes"] = modp
print(json.dumps(out, sort_keys=True, indent=1, default=str))
