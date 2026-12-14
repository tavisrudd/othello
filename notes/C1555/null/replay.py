"""Regression for the two published 176c2 columns at 23 through C1555's measurement."""
from pathlib import Path
import json
import sys

sys.dont_write_bytecode = True
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent / 'graph'), str(here.parents[1] / 'C1349/graphs/transport')]
import measure as m
import verify as v
from trace import CLASSES, class_counts

assert __debug__
p, ell = m.p, m.ell = 23, 7
F = m.field = m.GF(p)
m.twist.fixed_lines.PRIME = p
m.targets = list(zip(CLASSES, (2, 0, 0, 0)))
z = -11 % p
params = {'A': (z, 9), 'B': (729*pow(z, -1, p) % p, 3)}
ab = {name: m.root_coefficients(p, a) for name, (a, _) in params.items()}
a = m.elliptic_traces(sys.argv[2], p, ab)
assert a == {'A': 3, 'B': 3}
pencil = m.run_path(str(m.paper / 'elliptic-factor.py'))
original, m.triples = pencil['cubic_identity']()
E = m.EllipticCurve(F, [0, -1, 0, -77, 289])
G = E(0, 6)
assert G.order() == ell
expected = {9: [3,4,5,4,4], -9: [1,4,3,2,4],
            3: [3,3,5,5,6], -3: [0,3,2,2,6]}
output = {}
for name, (param, marking) in params.items():
    assert tuple(map(int, m.twist.coefficients(F(param))[0])) == ab[name]
    R = m.curve = m.EllipticCurve(F, ab[name])
    assert R.cardinality() == p+1-a[name] == 21
    full = min((P for P in R.points() if P.order() == 21), key=lambda P: tuple(map(int,P.xy())))
    gen = 15*full
    assert gen.order() == ell
    logs = {tuple(map(int, i*gen)): i*pow(6, -1, ell) % ell for i in range(ell)}
    m.logs = {tuple(map(int, P)): logs[tuple(map(int, 3*P))] for P in R.points()}
    for i in range(21):
        assert m.logs[tuple(map(int, 2*i*full))] == i % ell
    signs = []
    for s in (marking, -marking):
        assert s*s % p == param
        pencil['check_smooth'](original, F, 6/(F(s)-1))
        rows = [m.measure((s,j)) for j in range(4)]
        assert [r['count'] for r in rows] == [d['count'] for d in class_counts(p,a[name])]
        x,y,b,c,d = raw = [rows[0]['logs'][0]] + [r['log'] for r in rows]
        assert [r['logs'] for r in rows] == [[x,x,y,y,0],[b,0,0,0,0],
                                             [c,0,0,0,0],[d,d,d,0,0]]
        assert raw == expected[s], (raw, expected[s])
        shadow = 8*(5*x+5*y+2*b+d) % ell
        signs.append(dict(s=s, rows=rows, raw=raw, shadow=shadow))
    mean = sum(r['shadow'] for r in signs)*pow(2,-1,ell) % ell
    P = tuple(map(int,gen.xy()))
    if name == 'A':
        Q = v.velu(P,*ab[name],3*(z-5)*(z+27) % p,p)
        degree = 3
    else:
        Q = v.scale(P,-21*pow(11,-1,p) % p,p)
        degree = 1
    T = E((F(Q[0])+192)/24**2, F(Q[1])/24**3)
    assert T == (4 if name == 'A' else 2)*G
    result = degree**2 * mean * T
    assert result == (0 if name == 'A' else 1)*G
    output[name] = dict(root=ab[name], full=list(map(int,full.xy())), primary=P,
                        signs=signs, mean=mean, image=list(map(int,T.xy())),
                        result=list(map(int,result)))
print(json.dumps(dict(p=p,ell=ell,columns=output),sort_keys=True,indent=2))
