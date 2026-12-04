"""Convert the archive's JSON witnesses into a PARI/GP data file (data only, no computation).
Usage: python3 export_witnesses.py ARCHIVE_DIR > witnesses.gp"""
import json, sys, pathlib
A = pathlib.Path(sys.argv[1])
d = json.loads((A/"descent_models.json").read_text())
u = json.loads((A/"selmer_unit_coordinates.json").read_text())
o = json.loads((A/"hecke_unit_overgroup.json").read_text())
r = json.loads((A/"residue_markings.json").read_text())
def vec(xs): return "[" + ",".join(str(x) for x in xs) + "]"
print("Mpol = Pol(%s, 'x);" % vec(reversed(d["M_absolute_ascending"])))
print("Kpol = Pol(%s, 'y);" % vec(reversed(d["octic_ascending"])))
for k in "abc": print("img_%s = %s;" % (k, d["image_of_" + k]))
# K-polys: coefficient lists ascending in x, each coefficient ascending in y (generator of K)
def kpoly(P):
    return "Pol(%s,'x)" % vec("Pol(%s,'y)" % vec(reversed(c)) for c in reversed(P))
print("hl = %s;" % kpoly(d["h_l_over_K"]))
print("dualker = %s;" % kpoly(d["dual_kernel_over_K"]))
print("dK = Pol(%s,'y);" % vec(reversed(d["d_in_K"])))
print("basis_sha_archive = \"%s\";" % d["pari_integral_basis_sha256"])
print("U4 = %s;" % vec(vec(v) for v in u))
print("U8 = %s;" % vec(vec(v) for v in o["units"]))
print("OLD = %s;" % vec(vec(v) for v in o["old_generators"]))
print("TB = %s;" % vec("[%d,%s,%d]" % (e["q"], json.dumps(e["torsion_basis_xy"]), e["weil_pairing"]) for e in r["split_primes"]))
