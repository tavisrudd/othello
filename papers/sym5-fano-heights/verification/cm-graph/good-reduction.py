"""Jacobian tests on the two special fibres and the plane discriminant."""
import json
from itertools import combinations
from sage.all import GF, PolynomialRing

if not __debug__:
    raise RuntimeError("Assertions required")
F = GF(97)
R = PolynomialRing(F, names=("a","b","x","y","w"))
a,b,x,y,w = R.gens()
out = []
for s in [F(30), F(67)]:
    assert s*s == F(27)
    t = 6/(s-1)
    A, B = t*a+(t+3)*b, -(t+3)*a-3*b
    C = t*(a**3+a*a*b-2*a*b*b-b**3)-3*a*b*(a+b)+(3*a-t*b)*x*x
    Q = A*B - t*t*x*x
    cubic = C + A*y*y + B*w*w + 2*t*x*y*w
    d, e = C.gradient(), Q.gradient()
    minors = [d[i]*e[j]-d[j]*e[i] for i,j in combinations(range(3),2)]
    ideals = [cubic.gradient(), [y,w,*d], [y,w,*e], [C,Q,y,w,*minors]]
    dims = [int(R.ideal(gens).dimension()) for gens in ideals]
    assert dims == [0]*4
    out.append(dict(mark=int(s), parameter=int(t), cone_dimensions=dims))
print(json.dumps(out, indent=2, sort_keys=True))
