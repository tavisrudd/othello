"""Check by scalar closure, independently of solver, orbit indices and ordering."""
from pathlib import Path
from itertools import product, combinations
def pt(v):
    v=tuple(v)
    assert any(v) and len(v)==5 and all(a in range(3) for a in v)
    return v if next(a for a in v if a)==1 else tuple((-a)%3 for a in v)
lines=[]
for row in Path(__file__).with_name('pencil.txt').read_text().splitlines():
    points=[pt(map(int,a)) for a in row.split()]
    assert len(points)==len(set(points))==4
    for x,y in combinations(points,2):
        assert pt((i+j)%3 for i,j in zip(x,y)) in points
        assert pt((i-j)%3 for i,j in zip(x,y)) in points
    for i in range(5):
        lines.append(frozenset(pt(x[i:]+x[:i]) for x in points))
assert len(set(lines))==len(lines)==35
assert set.union(set(),*lines)=={pt(x) for x in product(range(3),repeat=5) if any(x)}
assert all(any(l!=r and l&r for r in lines) for l in lines)
print('PASS: 35 distinct shared lines covering all 121 points')
