"""Exact modular symbol sum for the auxiliary Heegner discriminant."""
import json
from sage.all import EllipticCurve, QQ, kronecker_symbol as chi
E=EllipticCurve(QQ,[-1815,-29282])
D=-95
assert E.conductor()==4356
split=[int(chi(D,p)) for p in (2,3,11)]
assert split==[1,1,1]
symbol=E.modular_symbol(sign=-1,implementation="eclib")
total=sum(chi(D,a)*symbol(QQ(a)/abs(D)) for a in range(abs(D)) if chi(D,a))
assert total
print(json.dumps(dict(curve="4356c2",D=D,split=split,minus_symbol_sum=str(total)),sort_keys=True))
