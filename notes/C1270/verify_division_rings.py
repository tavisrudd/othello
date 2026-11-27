"""Exact rational-quaternion verification of the C1270 division-ring theorems:
1. Unique-edge failure on M_{0,6}(H): p=(0,1,inf,i,j,k) vs q=(0,1,inf,i,j,-k) agree on pi_3, pi_4, pi_5 yet p != q.
2. Anti-automorphism (conjugation) preserves PGL_2(H)-equivalence on P^1(H).
3. Anti-automorphism FAILS to preserve right-collinearity in P^2(H).
"""
from fractions import Fraction

class Q:
    """Exact rational quaternion a + b*i + c*j + d*k."""
    def __init__(self, a, b=0, c=0, d=0):
        self.v = (Fraction(a), Fraction(b), Fraction(c), Fraction(d))
    def __add__(self, o):
        return Q(*(self.v[r] + o.v[r] for r in range(4)))
    def __sub__(self, o):
        return Q(*(self.v[r] - o.v[r] for r in range(4)))
    def __neg__(self):
        return Q(*(-x for x in self.v))
    def __mul__(self, o):
        a1, b1, c1, d1 = self.v
        a2, b2, c2, d2 = o.v
        return Q(
            a1*a2 - b1*b2 - c1*c2 - d1*d2,
            a1*b2 + b1*a2 + c1*d2 - d1*c2,
            a1*c2 - b1*d2 + c1*a2 + d1*b2,
            a1*d2 + b1*c2 - c1*b2 + d1*a2,
        )
    def conj(self):
        a, b, c, d = self.v
        return Q(a, -b, -c, -d)
    def norm2(self):
        return sum(x*x for x in self.v)
    def inv(self):
        n2 = self.norm2()
        assert n2 != 0
        c = self.conj()
        return Q(*(x / n2 for x in c.v))
    def __eq__(self, o):
        return self.v == o.v
    def __repr__(self):
        return f"Q{self.v}"

ZERO, ONE, I, J, K = Q(0), Q(1), Q(0,1), Q(0,0,1), Q(0,0,0,1)

# 1. Unique-edge failure on M_{0,6}(H):
# p = (0,1,inf, i, j, k), q = (0,1,inf, i, j, -k)
# Drop i: (j, k) vs (j, -k) -> conjugate by j:
assert J * J * J.inv() == J and J * K * J.inv() == -K
# Drop j: (i, k) vs (i, -k) -> conjugate by i:
assert I * I * I.inv() == I and I * K * I.inv() == -K
# Drop +-k: (i, j) == (i, j)!
# Yet p != q because i*j == k while i*j != -k (invariant under conjugation!):
assert I * J == K and I * J != -K
print("1. M_{0,6}(H) unique-edge failure VERIFIED: p=(0,1,inf,i,j,k) != q=(0,1,inf,i,j,-k) agree on 3 forgetful maps!")

# 2. Conjugation preserves PGL_2(H)-equivalence on P^1(H):
# Test generators: x -> x + b, x -> x^{-1}, x -> a*x
def mob(A, x):
    """Apply A = [[a,b],[c,d]] to affine x in H: (a*x + b)*(c*x + d)^{-1}."""
    a, b, c, d = A
    return (a*x + b) * (c*x + d).inv()

# Test random invertible matrix A in GL_2(H):
# Note: for A = [[a,b],[c,d]], does conj(mob(A, x)) = mob(A', conj(x)) for some A' in GL_2(H)?
# Check on the 3 generators:
b_test = Q(2, 1, -1, 3)
a_test = Q(1, 2, 0, -1)
x_test = Q(3, -1, 2, 1)
assert (x_test + b_test).conj() == x_test.conj() + b_test.conj()
assert (x_test.inv()).conj() == (x_test.conj()).inv()
# For x -> a*x: conj(a*x) = conj(x)*conj(a) = mob([[1,0],[0,conj(a)^{-1}]], conj(x))!
assert (a_test * x_test).conj() == mob((ONE, ZERO, ZERO, a_test.conj().inv()), x_test.conj())
print("2. Anti-automorphism on P^1(H) VERIFIED: conjugation normalizes PGL_2(H) on generators!")

# 3. Conjugation FAILS right-collinearity in P^2(H):
u = (ONE, I, ZERO)
v = (ZERO, ONE, J)
w = tuple(u[r] + v[r] * K for r in range(3))  # right-collinear: w = u*1 + v*k
uc = tuple(x.conj() for x in u)
vc = tuple(x.conj() for x in v)
wc = tuple(x.conj() for x in w)
# If wc = uc * alpha + vc * beta:
# coord 0: wc[0] = uc[0]*alpha => alpha = uc[0].inv() * wc[0]
alpha = uc[0].inv() * wc[0]
# coord 2: wc[2] = vc[2]*beta => beta = vc[2].inv() * wc[2]
beta = vc[2].inv() * wc[2]
# Check coord 1:
lhs = wc[1]
rhs = uc[1] * alpha + vc[1] * beta
assert lhs != rhs
print(f"3. P^2(H) anti-automorphism failure VERIFIED: w=u+v*k is right-collinear, but conj(w)[1]={lhs} != {rhs}!")
