"""Bind the marked sums to the eligibility checks and both transport implementations."""
import argparse
import itertools
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCREEN = HERE.parent / "screen"
ROOT = HERE.parents[2]
PAPER = ROOT / "papers/sym5-fano-selmer/verification"


def load(path):
    return json.loads(path.read_text())


def detectors():
    rows = load(PAPER / "k1_independence_row.json")["rows"]
    vectors = {row["p_mod_7"]: row["raw_to_unit_graph"] for row in rows}
    relation = next(row["raw_relations"] for row in load(PAPER / "detector_rows.json")
                    if (row["p"], row["ell"]) == (23, 7))
    return {p: {"raw_to_unit_graph": vectors[p % 7], "raw_relations": relation if p % 7 == 2 else []}
            for p in (349,359)}


def assemble(directory, control, native):
    geometry = load(SCREEN / "geometry.json")
    keys = ("p", "source", "s", "parameter", "order", "root_a4_a6")
    local = {row["p"]: row for row in map(json.loads, control.read_text().splitlines())}
    files, facts = [], []
    forms = detectors()
    for g in geometry:
        p, source, s = g["p"], g["source"], g["s"]
        path = directory / f"{p}-{source}-{s}.json"
        files.append(path)
        r = load(path)
        assert all(r[key] == g[key] for key in keys)
        assert r["seven_torsion_generator"] == local[p][f"{source}_generator"]
        counts, orbits, chords = 0, 0, 0
        for cl, expected in zip(r["classes"], g["classes"], strict=True):
            assert cl["permutation"] == expected["permutation"]
            closed = {int(k):v for k,v in cl["closed_points"].items()}
            assert all(v >= 0 and k >= 1 for k,v in closed.items())
            n = sum(k*v for k,v in closed.items())
            assert n == cl["count"] == expected["count"]
            assert 0 < cl["chord_checks"] <= sum(closed.values())
            counts += n
            orbits += sum(closed.values())
            chords += cl["chord_checks"]
        raw = [r["classes"][i]["logs"][j] for i,j in ((0,0),(0,2),(1,0),(2,0),(3,0))]
        detector = forms[p]
        assert all(sum(x*y for x,y in zip(row, raw)) % 7 == 0 for row in detector["raw_relations"])
        root_log = 8 * sum(x*y for x,y in zip(detector["raw_to_unit_graph"], raw)) % 7
        facts.append(dict(p=p,source=source,s=s,raw=raw,root_log=root_log,
                          half_log=local[p][source+"_half_trace_multiplier"]*root_log % 7,
                          fixed_lines=counts,orbits=orbits,transverse_chords=chords))
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)/"detectors.json"
        path.write_text(json.dumps(forms))
        detail = json.loads(subprocess.check_output([sys.executable, "-B",str(SCREEN/"graphs.py"),
                             "transport","--detectors", str(path), *files],text=True))
    matrix = []
    for row in detail["rows"]:
        p = row["p"]
        assert row["target_generator"] == local[p]["target_generator"]
        pair = []
        for source, letter in (("z","A"),("w","B")):
            ms = [m for m in facts if m["p"] == p and m["source"] == source]
            assert len(ms) == 2 and ms[0]["s"] == -ms[1]["s"]
            total = sum(m["half_log"] for m in ms) % 7
            assert total == row[letter]["log"]
            pair.append(total)
        matrix.append(pair)
    assert [r["p"] for r in detail["rows"]] == [349,359]
    (a,b),(c,d) = matrix
    det = (a*d-b*c) % 7
    kernel = [[i,j] for i,j in itertools.product(range(7),repeat=2)
              if (a*i + b*j) % 7 == (c*i + d*j) % 7 == 0]
    rank = {1:2, 7:1, 49:0}[len(kernel)]
    assert (det != 0) == (rank == 2)
    if native:
        encoded = f"2 2 {a} {b} {c} {d}\n"
        result = subprocess.check_output([native], input=encoded, text=True).split()
        assert int(result[0]) == rank
        basis = [[int(k) for k in word] for word in result[1:]]
        assert len(basis) == 2-rank and all(v in kernel and v != [0,0] for v in basis)
    print(json.dumps({"primes":[349,359],"matrix_A_B_mod_7":matrix,"determinant_mod_7":det,
                      "rank_mod_7":rank,"kernel_mod_7":kernel,"markings":facts,
                      "transports":detail["rows"]},indent=2,sort_keys=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    parser.add_argument("--control",type=Path,default=HERE/"transport-control.jsonl")
    parser.add_argument("--native",type=Path)
    args = parser.parse_args()
    assemble(args.directory,args.control,args.native)
