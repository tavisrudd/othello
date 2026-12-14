"""Independent proof by linear recurrence on cubic coefficients and direct expansion."""
from itertools import product
from pathlib import Path
def canon(x):
    assert any(x) and len(x)==7 and all(a in (0,1,2) for a in x)
    return min(x,tuple(-a%3 for a in x))
def span(a,b):
    return {canon(tuple((s*x+t*y)%3 for x,y in zip(a,b)))
            for s,t in product(range(3),repeat=2) if s or t}
def shifted(v,i):
    # Multiply polynomials by X^i and reduce X^3-X-1 over F3.
    def reduce3(x):
        y=[0]*i+list(x)
        while len(y)>3:
            c=y.pop()
            y[-3]+=c
            y[-2]+=c
        return tuple(a%3 for a in y)
    return canon(reduce3(v[:3])+reduce3(v[3:6])+v[6:])
rows=Path(__file__).with_name('orbit.txt').read_text().splitlines()
assert len(rows)==24
covered=set()
for j in range(0,24,2):
    for i in range(13):
        pair=set()
        for row in rows[j:j+2]:
            points=[shifted(canon(tuple(map(int,s))),i) for s in row.split()]
            assert len(points)==4 and set(points)==span(*points[:2])
            pair.update(points)
        assert len(pair)==7 and pair.isdisjoint(covered)
        covered.update(pair)
p=(0,)*6+(1,)
assert {canon(v) for v in product(range(3),repeat=7) if any(v)}-covered=={p}
assert len(covered)==1092
extra=span(p,(1,0,0,0,0,0,0))
assert len(extra&covered)==3 and len(extra|covered)==1093
print('PASS: 156 disjoint pairs plus one line cover all 1093 points')
