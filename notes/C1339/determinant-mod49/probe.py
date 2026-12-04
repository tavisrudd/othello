"""Check a local Euler multiplier and the eight-line lifting obstruction modulo 49."""
import ast
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile

MOD = 49
RELEASE = Path.home() / ".cache/ergodis/target/ergodis-private/release"


def relation(name, tuples):
    def emit(row):
        if isinstance(row, int):
            return str(row)
        return "(" + ",".join(map(str, row)) + ")"
    return "def " + name + " = {" + "; ".join(map(emit, tuples)) + "}"


def witness_rows():
    certificate = Path(__file__).resolve().parents[1] / "local-log-probe/certificate.txt"
    lines = certificate.read_text().splitlines()
    matrix = next(s for s in reversed(lines) if s.startswith("projected kernel logs = "))
    pairs = [[int(item) for item in row.split(",")] for row in
             matrix.split(" = ")[1][1:-1].split(";")]
    first, second, determinant = ast.literal_eval(lines[-1].split(" = ")[1])
    assert determinant == 1
    return pairs[first-1] + pairs[second-1]


def query():
    ring = range(MOD)
    tables = [
        relation("unitrootresidue", range(5, MOD, 7)),
        relation("pin", range(1, MOD, 7)),
        relation("low", range(0, MOD, 7)),
        relation("timesseven", [(t, 7*t) for t in range(7)]),
        relation("square", [(x, x*x % MOD) for x in ring]),
        relation("cubic", [(x, x**3 % MOD) for x in ring]),
        relation("oppositeaffine", [(x, (-2*x-7) % MOD) for x in ring]),
        relation("oneminus", [(x, (1-x) % MOD) for x in ring]),
        relation("weightseven", [(x, 7*x % MOD) for x in ring]),
        relation("add", [(a,b,(a+b) % MOD) for a in range(0, MOD, 7) for b in range(0, MOD, 7)]),
        relation("reciprocal", [(a,pow(a,-1,MOD)) for a in ring if a % 7]),
        relation("scale", [(a,b,a*b % MOD) for a in range(0,MOD,7) for b in range(1,MOD,7)]),
        relation("product", [(a,b,a*b % MOD) for a in ring for b in range(1,MOD,7)]),
    ]
    a, b, c, d = witness_rows()
    # Only operand residues are restricted. The native join computes possible minors.
    for name, left, right in (("ad", a, d), ("bc", b, c)):
        tables.append(relation(name, [(x, y, x*y % MOD) for x in range(left, MOD, 7)
                                      for y in range(right, MOD, 7)]))
    tables.append(relation("subtract", [(x, y, (x-y) % MOD) for x in range(a*d % 7, MOD, 7)
                                       for y in range(b*c % 7, MOD, 7)]))
    rules = """
def adpossible(x) = exists(a: exists(d: ad(a,d,x)))
def bcpossible(y) = exists(b: exists(c: bc(b,c,y)))
def liftedwedge(z) = exists(x: adpossible(x) and exists(y: bcpossible(y) and subtract(x,y,z)))
def alpha(x) = unitrootresidue(x) and exists(y: square(x,y) and oppositeaffine(x,y))
def inverse(y) = exists(x: alpha(x) and reciprocal(x,y))
def boundary(a) = exists(y: inverse(y) and oneminus(y,a))
def innerpow(c) = exists(y: inverse(y) and cubic(y,c))
def weighted(w) = exists(c: innerpow(c) and weightseven(c,w))
def inner(b) = exists(w: weighted(w) and oneminus(w,b))
def halfproduct(v) = exists(a: boundary(a) and exists(b: inner(b) and product(a,b,v)))
def multiplier(e) = exists(v: halfproduct(v) and square(v,e))
def move(t,u,d) = pin(u) and exists(h: timesseven(t,h) and scale(h,u,d))
def after(t,u,v,w) = low(v) and exists(d: move(t,u,d) and add(v,d,w))
def difference(t,u,v,q) = exists(w: after(t,u,v,w) and add(v,q,w))
def minor(t,u,v,d) = exists(q: difference(t,u,v,q) and scale(q,u,d))
"""
    return "\n".join(tables) + "\n" + rules


def evolve(directory, rows):
    fields = ["transvection", "first_lift_digit", "second_lift_digit"]
    for label, held in (("train", False), ("holdout", True)):
        selected = [(t,(u-1)//7,v//7,d) for t,u,v,d in rows if (v//7 in (2,5)) == held]
        records = [dict(id=i, expected=d == 0, values=[t,a,b])
                   for i,(t,a,b,d) in enumerate(selected)]
        body = "".join(json.dumps(r)+"\n" for r in records)
        header = dict(schema="ergodis-campaign-data-v0", presentation="lift-"+label,
                      problem="lift", fields=fields, rows=len(records),
                      generator=dict(name="finite-determinants", version="1",
                                     digest=hashlib.sha256(body.encode()).hexdigest()))
        (directory / ("lift-"+label+".jsonl")).write_text(json.dumps(header)+"\n"+body)
    worker = os.environ.get("ERGODIS_EVOLVE", RELEASE / "hadamard")
    run = subprocess.run([worker, "evolve", "blind-holdout", "--data-dir", directory,
                          "--run-root", directory / "run"], check=True, text=True,
                         capture_output=True, timeout=90)
    return json.loads(run.stdout)["corpora"][0]


def main():
    with tempfile.TemporaryDirectory() as temp:
        directory = Path(temp)
        source = directory / "lift.rel"
        source.write_text(query())
        worker = os.environ.get("ERGODIS_TOOLS", RELEASE / "ergodis-tools")
        run = subprocess.run([worker, "rel-lower", "--source-file", source, "--readout",
                              "--max-rows", "8192", "--max-tuples", "512", "--values", "8192"],
                             check=True, text=True, capture_output=True, timeout=90)
        receipt = json.loads(run.stdout)
        assert receipt["ok"] and receipt["verified"] and receipt["checkers_agree"], receipt
        results = {row["name"]: sorted(tuple(map(int,t)) for t in row["shown"])
                   for row in receipt["closure"]}
        rows = results["minor"]
        assert len({(t,u,v) for t,u,v,d in rows}) == len(rows) == 343
        assert all(d == 7*t for t,u,v,d in rows)
        lifts = [z for (z,) in results["liftedwedge"]]
        assert lifts == list(range(1, 49, 7))
        assert results["multiplier"] == [(18,)]
        record = evolve(directory, rows)
        assert record["proposed_plan"]["program"] == [
            {"name":"transvection", "op":"field"}, {"op":"const", "value":0}, {"op":"eq"}]
        assert record["holdout_perfect"] == 1
        print(json.dumps(dict(source_sha256=receipt["source_sha256"], checked=receipt["verified"],
                              ordinary={key:results[key] for key in
                                        ("alpha","inverse","boundary","inner","multiplier")},
                              compatible_local_minor_residues=lifts, local_residual_rows=witness_rows(),
                              lift_count=len(rows),
                              determinants_by_t=[sorted({d for t,u,v,d in rows if t==i})
                                                 for i in range(7)],
                              evolve=record), sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
