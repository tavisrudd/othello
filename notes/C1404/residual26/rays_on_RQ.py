"""Exact (over Q) evaluation of the 36 interpolated quadrics at the 129 rays from the vertex."""
import json, sympy as sp
from collections import Counter
X = sp.symbols('a1 a2 a3 a4 b1 b2 b3 b4 c1 c2 c3 c4')
qs = [sp.sympify(s) for s in json.load(open('quadrics_Q.json'))['quadrics']]
d = json.load(open('pieces.json'))
res = Counter()
for k, v in d['rays'].items():
    sub = dict(zip(X, [sp.Rational(c) for c in v]))
    res[(d['kd'][int(k)], all(q.subs(sub) == 0 for q in qs))] += 1
print('(vertex kernel, on RQ): count', sorted(res.items()))
