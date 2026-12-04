"""Independent exact positive-part formula and rejection controls."""
from fractions import Fraction
from itertools import combinations
from math import factorial, prod
from subprocess import run
import sys

def hinge(intercept, slopes):
    # E[(intercept + sum slopes_j t_j)_+], t_j uniform on [0,3].
    widths = [3*s for s in slopes if s]
    r = len(widths)
    numerator = sum((-1)**(r-j) * max(0, intercept + sum(subset))**(r+1)
                    for j in range(r+1) for subset in combinations(widths,j))
    return Fraction(numerator, factorial(r+1)*prod(widths))

def test(name, rows, expected):
    data = f"{len(rows[0])-1} {len(rows)}\n" + '\n'.join(' '.join(map(str,row)) for row in rows)
    result = run([sys.argv[1]],input=data,text=True,capture_output=True,check=True).stdout.strip()
    assert Fraction(result.split(' mean=')[1].split()[0]) == expected, (name,result,expected)
    print(name, result)

# Tate minimal coordinates x = scale² X_q + r; r = (4 + scale²)/12.
b2,b4,b6 = -4,-154,1156
c4=b2*b2-24*b4
c6=-b2**3+36*b2*b4-216*b6
center=Fraction(4*c4-c6,12*c4)
assert (c4**3-c6**2)//1728 == -2**8*11**3
assert center.denominator%11 and (center.numerator-8*center.denominator)%11==0
print(f"Tate control c4={c4} c6={c6} rational_center={center}")
test('circle',[[0,1],[3,-1]],Fraction(3,4))
test('circle times 11',[[1,1],[4,-1]],Fraction(7,4))
test('three consecutive cells',[[0,2],[1,0],[6,-2]],Fraction(5,6))
for slopes,b in [([1,1],3),([-2,1],1),([1]*5,3)]:
    # min(dot(slopes,t),b) = b - (b - dot(slopes,t))_+.
    test('mixed hinge',[[0,*slopes],[b,*([0]*len(slopes))]],
         b-hinge(b,[-s for s in slopes]))
# Denominator 11 needs exact fallback after a modularly singular active set.
test('residual singular normal',[[0,11],[1,0]],Fraction(65,66))
for invalid in ['0 1 0','1 2 1 5','1 1 1001 0','5 2 0 1000 0 0 0 0 1 0 0 0 0 0']:
    verdict=run([sys.argv[1]],input=invalid,text=True,capture_output=True)
    assert verdict.returncode!=0
print('four invalid or out-of-budget inputs refused')
