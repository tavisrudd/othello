"""Independent determinant replay. No imports from the generator or scout."""

import json
from collections import Counter
from itertools import combinations
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("enable assertions")
here = Path(__file__).resolve().parent
g = run_path(str(here.parent / "2026-08-30-c80-hall-helper.py"))["Game"](23)


def point(i):
    assert type(i) is int and 0 <= i < 529
    return divmod(i, 23)


def pts(*ids):
    return frozenset(map(point, ids))


def legal(s):
    return {23 * x + y for x, y in g.legal(s)}


def defects(s):
    return {23 * x + y for x, y in g.defects(s)}


def check_node(s, level, rows):
    assert level == g.omega(s)
    if not level:
        assert not rows and g.boundary_grundy(s) == 0
        return []
    assert len(rows) == len(dict(rows)) and dict(rows).keys() == legal(s)
    out = []
    for x, y in rows:
        assert y in legal(s | pts(x))
        t = s | pts(x, y)
        assert g.omega(t) < level
        out.append(t)
    return out


a = pts(0, 24, 58, 77, 98, 237, 410, 333)
b = pts(0, 24, 58, 77, 237, 410, 423, 496)
left, right = a | pts(171, 496), b | pts(98, 333)
assert right == a | pts(423, 496)
proof = json.loads((here / "proof.json").read_text())
nodes = {pts(*s): (w, rows) for s, w, rows in proof}
assert len(nodes) == len(proof)
seen = set()
todo = [a, b]
for root in todo:
    for p in root:
        assert p in g.legal(root - {p})
while todo:
    s = todo.pop()
    if s not in seen:
        seen.add(s)
        todo.extend(check_node(s, *nodes[s]))
assert seen == nodes.keys()
print(len(seen), "nodes,", sum(len(r) for _, r in nodes.values()), "responses")

# Verify the shared core and the exact effect of every lifted response.
line = {131, 255, 304, 389}
for s, mate, extras, level in [
    (left, 423, {160: 278, 278: 160, 200: 389}, 2),
    (right, 171, {212: 269, 269: 212, 278: 171, 347: 389, 510: 212}, 3),
]:
    pair = {199, mate}
    core = line | pair
    assert legal(s) == core | extras.keys()
    assert g.omega(s) == level and defects(s) == {199}
    for x, y in combinations(core, 2):
        assert y in legal(s | pts(x))
        assert legal(s | pts(x, y)) & core == (
            pair if {x, y} <= line else core - {x, y}
        )
    assert all(
        not legal(s | pts(*sub))
        for sub in combinations(core, 4)
        if len(set(sub) & line) == 2
    )
    for x, y in {
        **extras,
        131: 255,
        255: 131,
        304: 389,
        389: 304,
        199: mate,
        mate: 199,
    }.items():
        assert y in legal(s | pts(x))
        expected = set() if x in extras else line if x in pair else pair
        assert legal(s | pts(x, y)) == expected
    assert g.boundary_grundy(s) != 0 if s == right else g.boundary_grundy(s) == 0

# The compatibility graph alone would allow a third move after 278.
assert legal(right | pts(278)) == {171, 304}
assert 304 in legal(right | pts(171))
assert not legal(right | pts(171, 278))
assert g.collinear(*map(point, (171, 278, 304)))

# The distinguished exchanges must actually occur in the exported strategy.
for s, x, y in [
    (a, 171, 496),
    (a, 423, 496),
    (b, 98, 333),
    (b, 119, 347),
    (right, 199, 171),
]:
    assert dict(nodes[s][1])[x] == y
assert [g.omega(s) for s in (a, b, b | pts(98))] == [43, 51, 12]
assert {98, 333, 119} <= defects(b)
assert 199 in legal(b) and 199 not in defects(b) | defects(b | pts(98))
assert g.is_small_boundary(b | pts(199, 347))
assert g.is_small_boundary(b | pts(98, 199, 178))
assert 237 in [23 * x + y for x, y in b]
assert g.collinear(*map(point, (237, 119, 199)))
assert g.collinear(*map(point, (237, 347, 171)))
old = b | pts(119, 347)
assert legal(old) == {107, 189, 389}
assert legal(old | pts(189)) == {107, 389}
assert legal(old | pts(107)) == {189}
half = right | pts(199)
assert legal(half) == {131, 171, 212, 255, 304, 389}
assert {y for y in legal(half) if g.collinear(*map(point, (237, 347, y)))} == {171}
for y in legal(half):
    t = half | pts(y)
    if y in (212, 255):
        assert any(not legal(t | pts(x)) for x in legal(t))
    else:
        assert all(
            legal(t | pts(x))
            and all(not legal(t | pts(x, z)) for z in legal(t | pts(x)))
            for x in legal(t)
        )
        assert g.omega(t) == (2 if y == 171 else 0)
print("Shared strategy, graph control, defect birth and same-carrier transfer verified")


# Compare every fixed involution on the common core. Use 423 as the
# abstract name of the second free point on both boards.
def matchings(vertices):
    if not vertices:
        yield ()
        return
    x = min(vertices)
    for y in sorted(vertices - {x}):
        for rest in matchings(vertices - {x, y}):
            yield ((x, y),) + rest


def clean(s, edge):
    u = [171 if s == right and x == 423 else x for x in edge]
    outside = legal(s) - line - {199, 171 if s == right else 423}
    return not (legal(s | pts(*u)) & outside)


vertices = line | {199, 423}
for edge in combinations(sorted(vertices), 2):
    assert clean(left, edge)
    assert clean(right, edge) == (edge != (199, 255))
all_rules = list(matchings(vertices))
shared = [rule for rule in all_rules if all(clean(right, e) for e in rule)]
strict = [rule for rule in shared if (199, 423) not in rule]
assert (len(all_rules), len(shared), len(strict)) == (15, 12, 9)
print("15 core matchings, 12 shared, 9 strictly descending on both boards")

# Check every distinct one-off-line candidate independently of enumeration.

cases = json.loads((here / "line.json").read_text())["cases"]
geom_line = {i for i in range(529) if g.collinear(point(131), point(255), point(i))}
assert len(geom_line) == 23 and line <= geom_line
assert len({tuple(s) for s, _, _, _ in cases}) == len(cases)
for ids, w, n, d in cases:
    s = pts(*ids)
    assert len(s) == 11 and len(s & (left | pts(423, 199))) >= 6
    assert all(x in g.legal(s - {x}) for x in s)
    assert not (set(ids) & geom_line)
    assert legal(s) - geom_line == {w}
    assert len(legal(s) & geom_line) == n >= 4
    assert len(legal(s | pts(w))) == d
    assert not 3 <= d < n
assert Counter((n, d) for _, _, n, d in cases) == {(4, 4): 9, (4, 2): 1}
print("All ten one-off-line cases verified")
