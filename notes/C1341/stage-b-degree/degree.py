"""Total-degree Bezout bound for a generic five-abscissa relative probe."""
import json
from pathlib import Path
from dataclasses import dataclass
from importlib.util import module_from_spec, spec_from_file_location

src = Path(__file__).resolve().parents[2]/"C1339/mixed-sum/chart-circuit.py"
spec = spec_from_file_location("chart", src)
chart = module_from_spec(spec)
spec.loader.exec_module(chart)


@dataclass(frozen=True)
class Degree:
    """Maximum total degree of numerator and denominator of a rational expression."""
    amount: int

    def coerce(self, other):
        return other if isinstance(other, Degree) else Degree(0)

    def combine(self, other):
        return Degree(self.amount + self.coerce(other).amount)

    __add__ = __radd__ = __sub__ = __rsub__ = combine
    __mul__ = __rmul__ = __truediv__ = __rtruediv__ = combine

    def __neg__(self):
        return self

    def __pow__(self, power):
        return Degree(abs(power)*self.amount)

    def divide(self, other, reason):
        return self.combine(other)

    # The actual circuit also registers poles of the chosen dense chart.
    @property
    def circuit(self):
        return self

    @property
    def num(self):
        return self

    def require(self, factor, reason):
        return


def transport(point, mark, u, reciprocal):
    x,y = point
    if reciprocal:
        c = 3*u/(27/mark)**2
        return x/c**2, y/c**3
    z = mark**2
    d = z-5
    k = 3*d*(z+27)
    a = -27*d**2*(z+3)*(z+27)
    b = 54*d**3*(z+27)*(z**2+18*z-27)
    v = 2*(3*k**2+a)
    w = 4*(k**3+a*k+b)
    inv = 1/(x-k)
    return x+v*inv+w*inv**2, y*(1-v*inv**2-2*w*inv**3)


def add(p,q):
    x,y=p
    X,Y=q
    slope=(Y-y)/(X-x)
    out=slope**2-x-X
    return out,slope*(x-out)-y


# Addition limits (including inverse) are morphisms on the complete fibres.
# In a generic graph use generic secants, treating an origin translation as the identity.
one, var = Degree(0), Degree(1)
rows=((one,one,var,var,var),(one,one,var,var,var))
u=mark=var
polar=[]
bases=[]
for reciprocal, s in [(False,mark),(True,27/mark)]:
    t=6/(s-1)
    edge=chart.elliptic_edge(rows,t,s,chart.PERMUTATIONS[0],"edge")
    polar.append(transport(edge,s,u,reciprocal))
    q=s**2
    base_A=(3*(q**2+22*q+96*s+153),-108*(q**2+8*s**3+30*q+88*s+81))
    base_B=(3*(q+3)*(q+19),108*(q**2+22*q-7))
    bases.append([transport(b,s,u,reciprocal) for b in (base_A,base_B)])

# The two bases can belong to any edge after relabelling. Include all nine cases.
edges=[]
for i in [None,0,1]:
    for j in [None,0,1]:
        p,q=polar
        if i is not None: p=add(p,bases[0][i])
        if j is not None: q=add(q,bases[1][j])
        edges.append(add(p,q)[0].amount)
max_edge=max(edges)
# u,s are independent affine coordinates before the quartic cover relation.
# Incidence cubics multiplied by s−1 or 27−s have total degree at most four.
# The factor below overcounts ordered markings, the sign conventions and all
# inversion sheets; none of the selected factors lowers the upper bound.
group_bound = 4 * 2 * (32*120)**2 * 32
bound=group_bound * 4**9 * max_edge**5
k=1
while 11**k <= 2*bound: k+=1
print("Raw coordinate degree bound:",max_edge)
print("Bound for the signed primitive numerator's u-degree:",bound)
print("11-adic digits for unique signed integer extraction:",k)
assert k < 90

# Conditional extraction: require the independently verified congruence to
# apply to m before drawing any conclusion about the actual height.
cup = json.loads((Path(__file__).parent.parent/"stage-b-rigid-cup/certificate.json").read_text())["positive"]
q = int(cup["modulus"])
assert int(cup["cup"]) == 144 and q == 11**90
residue = 32*3840*144
assert 2*(bound+residue) < q
assert residue % 16 == 0
print("Conditional signed degree and scalar exponent:",residue,residue//16)
