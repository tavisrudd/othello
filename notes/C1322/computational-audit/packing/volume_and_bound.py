"""Fresh recomputation of the volume lower bound of B, the index bound and H_0 (lem:packing, eq:P0).

Independent of the archive code: stdlib only (decimal, fractions), different summation
algorithm (closed-form innermost sum (L+1)^2 instead of a sorted pair table).
"""
from decimal import Decimal, getcontext, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction
import bisect, math

getcontext().prec = 80
MESH, UNIT, RADIUS2 = 100, 10**8, 707

def cosh(t):
    e = t.exp()
    return (e + 1/e)/2

# upper bounds for 10^8 cosh(2r) at outer radii r = (i+1)/100, i = 0..299
costs = []
for i in range(1, 3*MESH+1):
    v = UNIT*cosh(Decimal(2*i)/MESH)
    c = int(v.to_integral_value(rounding=ROUND_CEILING))
    assert c - v > Decimal(10)**-40 or v == c  # ceiling unambiguous at 80 digits
    costs.append(c)
assert all(a < b for a, b in zip(costs, costs[1:]))
# condition 20 + 4*sum w_k cosh(2 r_k) <= 707, w = (1,2,2,2), with cosh replaced by costs/1e8
num = (RADIUS2-20)*UNIT
assert num % 4 == 0
budget = num//4      # sum w_k costs_k <= budget
total = 0
for i, ci in enumerate(costs):
    if ci + 6*costs[0] > budget: break
    for j, cj in enumerate(costs):
        r1 = budget - ci - 2*cj
        if r1 < 4*costs[0]: break
        for k, ck in enumerate(costs):
            r2 = r1 - 2*ck
            if r2 < 2*costs[0]: break
            L = bisect.bisect_right(costs, r2//2) - 1   # max l with 2 c_l <= r2
            total += (2*i+1)*(2*j+1)*(2*k+1)*(L+1)**2
vol = Fraction(3**4*total, 10**16)
claimed = Fraction(145541563595939920671, 2*10**15)
print("vol lower bound", vol, float(vol))
print("equals claimed:", vol == claimed)
# largest radius actually used (radius cap 3 inactive?)
print("max single-radius index used (weight 1):", max(i for i,c in enumerate(costs) if c+6*costs[0] <= budget)+1, "/ 300")

# index bound and H_0 from |det Omega|^2 = 1882169407600798.95521339629...
D = Decimal("1882169407600798.95521339629")
Dlo, Dhi = D, D + Decimal("1e-11")
covlo, covhi = Dlo/290709, Dhi/290709
vv = Decimal(vol.numerator)/Decimal(vol.denominator)
blo, bhi = 256*covlo/vv, 256*covhi/vv
print("index bound in [", blo, ",", bhi, "] floor", int(blo), int(bhi))
# pi to 80 digits (Machin)
def arctan_inv(n):
    x = Decimal(1)/n; s = x; k = 1; t = x
    while True:
        t *= -1/Decimal(n*n); k += 2; d = t/k
        if abs(d) < Decimal(10)**-78: break
        s += d
    return s
pi = 16*arctan_inv(5) - 4*arctan_inv(239)
q = 2**16*7**9*11**6
print("q_psi", q)
H0lo = (4*pi)**8*Dlo/(290709*q); H0hi = (4*pi)**8*Dhi/(290709*q)
print("H_0 in [", str(H0lo)[:24], ",", str(H0hi)[:24], "]")
print("eq:P0 bracket holds:", Decimal("0.859331523172514") <= H0lo and H0hi <= Decimal("0.859331523172515"))
print("12^4*290709 =", 12**4*290709)

# Hexagon area {max(|a|,|b|,|a-b|) <= r} = 3 r^2: exact polygon area via shoelace (vertices for r=1)
V = [(1,0),(1,1),(0,1),(-1,0),(-1,-1),(0,-1)]
area = abs(sum(V[i][0]*V[(i+1)%6][1]-V[(i+1)%6][0]*V[i][1] for i in range(6)))/2
print("hexagon area at r=1:", area, "(claimed 3)")
assert all(max(abs(a),abs(b),abs(a-b)) == 1 for a, b in V)
# 2(cosh2a+cosh2b+cosh2(a-b)) <= 2+4cosh2r on a dense grid (r = max(|a|,|b|,|a-b|)); equality at vertices
worst = -1e9
for ia in range(-300, 301):
    for ib in range(-300, 301):
        a, b = ia/100, ib/100
        r = max(abs(a), abs(b), abs(a-b))
        lhs = 2*(math.cosh(2*a)+math.cosh(2*b)+math.cosh(2*(a-b))); rhs = 2+4*math.cosh(2*r)
        worst = max(worst, (lhs-rhs)/rhs)
print("max relative (lhs-rhs)/rhs on grid |a|,|b|<=3:", worst, "(<= ~0 expected; 0 at hexagon vertices)")
# weights: 6 real places over the real free orbit (w=1, one embedding each), 3x6 complex places (w=2),
# length-three orbit: 3 complex places with |u|=1 => 6 embeddings contribute 6;  6 + sum w(2+4cosh) = 20 + 4 sum w cosh
print("constant term 6 + 2*(1+2+2+2) =", 6+2*(1+2+2+2), "(claimed 20); embeddings 6+18*2+3*2 =", 6+36+6)
