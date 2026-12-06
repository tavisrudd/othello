"""Check constants of the generic edge and both degree-three maps in characteristic zero."""
import json
from pathlib import Path
import sys
sys.dont_write_bytecode = True
base = Path(__file__).resolve().parents[3]/"papers/sym5-fano-selmer/verification"
sys.path.insert(0,str(base))
from twist_fixed_lines import quotient_chart
from sage.all import EllipticCurve, PolynomialRing, QuadraticField, QQ

K = QuadraticField(3,"v")
def coefficients(a):
    return [str(c) for c in K(a).list()]
out = []
for s in [3*K.gen(),-3*K.gen()]:
    t = 6/(s-1)
    constants = list(quotient_chart(s,6))
    for value in constants+[t,t+3]:
        a,b = K(value).list()
        denominator = a.denominator().lcm(b.denominator())
        # Bounding h((a+b sqrt(3))) by log max(D, |Da|+2|Db|).
        assert max(denominator,abs(denominator*a)+2*abs(denominator*b)) < 10**30
    out.append(dict(marking=coefficients(s),edge_constants=[coefficients(c) for c in constants]))
R = EllipticCurve(QQ,[-16335,790614])
E = EllipticCurve(QQ,[-1815,-29282])
x = PolynomialRing(QQ,"x").gen()
f = R.isogeny(x-99)
u = f.x_rational_map().parent().gen()
u0 = 99
U = 6*u0**2+2*R.a4()
V = 4*(u0**3 + R.a4()*u0+R.a6())
X = u+U/(u-u0)+V/(u-u0)**2
assert f.x_rational_map() == X
assert f.codomain().a4() == 3**4*E.a4()
assert f.codomain().a6() == 3**6*E.a6()
assert R.a4() == (-3)**2*E.a4() and R.a6()==(-3)**3*E.a6()
print(json.dumps(dict(markings=out,velu=[int(U),int(V)]),sort_keys=True,indent=2))
