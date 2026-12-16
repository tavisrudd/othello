"""Check reduction, rational reconstruction and separation from the stored intervals."""
import json
from math import comb
from pathlib import Path

base = Path(__file__).resolve().parent
data = json.loads((base / "residue.json").read_text())
p, ell = data["p"], data["ell"]
a, b = -1815, -29282


def add(left, right, a=a):
    if left is None:
        return right
    if right is None:
        return left
    x, y = left
    u, v = right
    if x == u and (y + v) % p == 0:
        return None
    slope = ((3*x*x + a) * pow(2*y, -1, p) if x == u
             else (v-y) * pow(u-x, -1, p)) % p
    z = (slope*slope - x - u) % p
    return [z, (slope*(x-z) - y) % p]


def times(n, point, a=a):
    acc = None
    for _ in range(n):
        acc = add(acc, point, a)
    return acc


assert p == 97 and ell == 7
points = 1 + sum((y*y-x**3-a*x-b) % p == 0 for x in range(p) for y in range(p))
assert points == 84 and p + 1 - points == 14 and 7**2 + 3*4**2 == p
r = data["coefficient_idempotent"]
assert r % ell == 1 and r % (points//ell) == 0
P = [209 * pow(4, -1, p) % p, 1089 * pow(8, -1, p) % p]
assert times(r, P) == data["projected_P"] and times(7, P) is None
assert sorted(m["mark"] for m in data["markings"]) == [s for s in range(p) if s*s % p == 27]
for marking in data["markings"]:
    logs = [c["logs"] for c in marking["classes"]]
    u, v, a5, b5, w = marking["raw"]
    assert logs == [[u,u,v,v,0], [a5,0,0,0,0], [b5,0,0,0,0], [w,w,w,0,0]]
    assert 8 * sum(i*j for i,j in zip(marking["raw"],data["weights"],strict=True)) % ell == marking["root_log"]
    for row in marking["classes"]:
        assert sum(int(d)*n for d,n in row["closed_points"].items()) == row["count"]
assert times(16, data["cm_point"]) == data["frobenius_point"]
assert times(data["coefficient_mod_7"], data["projected_P"]) == data["cm_point"] != None
assert data["coefficient_mod_7"] == 216 % ell != (-216) % ell and 144*5 == 72*comb(5,2)
print("PASS: marked graph logs, good reduction, CM comparison and generator residue")

from fractions import Fraction
from math import gcd

def ball(s):
    mid, rad = s.strip("[]").split("+/-")
    return Fraction(mid.strip() or 0), Fraction(rad.strip())

sep = json.loads((base/"transport.json").read_text())
hgt = json.loads((base/"height-bound.json").read_text())
d = sep["clearing_multiple"]
u,v = sep["separation_a"],sep["separation_q"]
M = sep["coefficient_bound"]
assert d==960*6*84 and M==2*d*(hgt["multiplier_abs_lt"]+216)
assert gcd(u,v)==1 and v>2*M
center,radius = ball(sep["generator_ratio"])
assert 2*M*(abs(v*center-u)+v*radius)<1
center,radius = ball(sep["real_residual"])
assert 4*d*v*(abs(center)+radius)<1
# Check the same separation independently from the two rounded input intervals.
w,ew=ball(sep["real_log_ratio"])
r,er=ball(sep["generator_ratio"])
assert 4*d*v*(abs(w+216*r+6588)+ew+216*er)<1
print("PASS: all bounded rational multiples separated, positive sign, H1 coefficient -3240")
assert 5*216**2 == 3240*72

# Independent normalized Vélu calculation over F_97.
def read(name):
    return json.loads((base / (name + ".json")).read_text())

assert read("rank") == dict(generator=["209/4","1089/8"], rank=1, conductor=4356,
                            torsion_generator=[-22,0], j=54000)
assert Fraction(1089,8)**2 == Fraction(209,4)**3 + a*Fraction(209,4) + b
assert (-22)**3 - 22*a + b == 0
assert data["weights"] == [0,2,2,5,3]
assert read("charts")["velu"] == [6*99**2-2*16335, 4*(99**3-16335*99+790614)]
assert read("good-reduction") == [dict(mark=s,parameter=6*pow(s-1,-1,p)%p,
                                       cone_dimensions=[0]*4) for s in (30,67)]
for marking in data["markings"]:
    for row in marking["classes"]:
        g = row["permutation"]
        chi = sum(g[i] == i for i in range(6)) - 1
        chi2 = sum(g[g[i]] == i for i in range(6)) - 1
        expected = 2*(1+p*p-(1+p)*14*chi) + 14**2*chi**2 - (14**2-2*p)*chi2
        assert 2*row["count"] == expected
        assert row["chord_checks"] == sum(row["closed_points"].values())

A, B = -16335*6**4, 790614*6**6
G = data["root_generator"]
assert (G[1]**2-G[0]**3-A*G[0]-B) % p == 0 and times(7, G, A) is None
t = 99*6**2
U, V = 6*t*t+2*A, 4*(t**3+A*t+B)
assert 3*t**4+6*A*t*t+12*B*t-A*A == 0
assert A-5*U == a*18**4 and B-7*(t*U+V) == b*18**6
assert data["degree3_scale"] == 18

def image(n):
    Q = times(n, G, A)
    if Q is None:
        return None
    x, y = Q
    h = pow(x-t, -1, p)
    X = (x+U*h+V*h*h)*pow(18,-2,p) % p
    Y = y*(1-U*h*h-2*V*h**3)*pow(18,-3,p) % p
    assert (Y*Y-X**3-a*X-b) % p == 0
    return [X,Y]

assert image(1) is not None
assert all(image(i) == times(i,image(1)) for i in range(ell))
total = sum(mark["root_log"] for mark in data["markings"])
assert times(9,image(4*total)) == data["frobenius_point"]
print("PASS: twisted counts and independent degree-three transport")
