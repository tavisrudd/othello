"""C1417: exact check that the hexagon space meets the pencil's rank <= 6 locus only on arcs/vertices.

The rank <= 6 locus of the block pencil (hc/hex_pencil_out.txt) consists of the planes
  type I_b : mu = 1 except on one 5-block b and the singleton block s;
  type II  : mu equal on the four 5-blocks, free on s, 1 on the apex block;
(and the line where only mu_s moves, contained in both). mu_b = 1/c_b^2 with z = sgn * c on blocks.
So c_b = +-1 on the blocks where mu = 1, and in type II the four 5-blocks have c = +-g.
For every sign choice we solve the hexagon ground equations (every nonsquare line of z and of 1/z
sums to 1) exactly for the remaining unknowns, and report each solution's number of distinct
values of z^2 (2 values = arc point, 1 = vertex).
Replay: python3 -B c1417_hex_trivial.py hex_pencil.json
"""
import itertools
import json
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "C1404"))
import sympy as sp  # noqa: E402
import c1404_exact26 as E  # noqa: E402

d = json.load(open(sys.argv[1]))
sgn, bof, apexb = d["signs"], d["block_of"], d["apex_block"]
sizes = {b: bof.count(b) for b in set(bof)}
single = [b for b in sizes if sizes[b] == 1][0]
fives = [b for b in sizes if sizes[b] == 5 and b != apexb]
assert len(fives) == 4
x, y = sp.symbols('x y')


def solve_case(cval):
    zs = [sp.Integer(sgn[k]) * sp.sympify(cval[bof[k]]) for k in range(25)]
    eqs = [sp.together(sum(zs[p] for p in l) - 1) for l in E.NSLINES]
    eqs += [sp.together(sum(1 / zs[p] for p in l) - 1) for l in E.NSLINES]
    nums = [sp.expand(sp.fraction(e)[0]) for e in eqs]
    nums = [n for n in nums if n != 0]
    if not nums:
        return "identically"
    sols = sp.solve(nums, [x, y], dict=True)
    out = []
    for s in sols:
        zz = [sp.simplify(z.subs(s)) for z in zs]
        if any(z == 0 for z in zz):
            continue
        sq = set(sp.nsimplify(sp.expand(z ** 2)) for z in zz) | {sp.Integer(1)}   # apex z_0 = 1
        out.append((s, len(sq)))
    return out


report = []
for b in fives:                                  # type I_b
    others = [o for o in fives if o != b]
    for signs in itertools.product([1, -1], repeat=3):
        cval = {apexb: 1, b: x, single: y}
        cval.update({o: sg for o, sg in zip(others, signs)})
        r = solve_case(cval)
        report.append(("I", b, signs, r))
for signs in itertools.product([1, -1], repeat=4):  # type II (g = x)
    cval = {apexb: 1, single: y}
    cval.update({o: sg * x for o, sg in zip(fives, signs)})
    r = solve_case(cval)
    report.append(("II", None, signs, r))
bad = 0
for t, b, signs, r in report:
    if r == "identically":
        print(t, b, signs, "IDENTICALLY SATISFIED (positive-dimensional)"); bad += 1
        continue
    for s, nv in r:
        tag = "vertex" if nv == 1 else ("arc" if nv == 2 else "OTHER")
        if tag == "OTHER":
            vals = [sp.N(v, 30) for v in s.values()]
            unimod = all(abs(abs(v) - 1) < 1e-20 for v in vals)
            tag += " unimodular" if unimod else " not-unimodular (complex ground state, not real)"
            bad += unimod
        print(t, b, signs, s, "z^2 values:", nv, tag)
print("cases", len(report), "non-arc UNIMODULAR solutions", bad)
