"""Compare the independently attached places (places_independent.txt, from units.gp) with the
archive's residue_markings.json.  Usage: python3 compare_markings.py ARCHIVE_DIR places_independent.txt"""
import json, sys, pathlib
arch = json.loads((pathlib.Path(sys.argv[1]) / "residue_markings.json").read_text())
mine, res = {}, {}
for line in open(sys.argv[2]):
    t = line.split(None, 4) if not line.startswith("R ") else None
    if t:
        q, L, gx, gy, rts = int(t[0]), int(t[1]), int(t[2]), int(t[3]), json.loads(t[4])
        mine[(q, L)] = ([gx, gy], rts)
    else:
        _, u, L, v = line.split(None, 3); res[(int(u) - 1, int(L))] = json.loads(v)
bad = 0
for sp in arch["split_primes"]:
    q = sp["q"]
    for e in sp["lines"]:
        g, rts = mine[(q, e["line"])]
        if g != e["generator"] or rts != e["places_sigma_0_to_5"]:
            bad += 1; print("mismatch", q, e["line"], g, e["generator"])
    for j, u in enumerate(sp.get("units", [])):
        for L, r in enumerate(u["residues_by_line"]):
            if res[(j, L)] != r: bad += 1; print("residue mismatch", q, j, L)
print("lines compared:", sum(len(sp["lines"]) for sp in arch["split_primes"]),
      "unit residue rows compared:", sum(8 * len(sp.get("units", [])) for sp in arch["split_primes"]), "mismatches:", bad)
