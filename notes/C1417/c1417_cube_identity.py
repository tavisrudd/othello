"""C1417 attack 1: does the order-26 'cube' identity for 1/f factor?

f(i,j) = A(i) + B(j) + C(i+j) on F_5^2 (ridge sums along the square directions). The operator
D = Delta_(0,1) Delta_(1,0) Delta_(1,-1) annihilates exactly these functions (Fourier multiplier
vanishes on the three dual lines). Two of its eight terms cancel, leaving six:
  (D g)(x) = -g(0,0) + g(0,1) + g(1,-1) - g(1,1) - g(2,-1) + g(2,0)   (offsets from x).
We expand D(1/f) over its common denominator and factor the numerator over Q.
Replay: python3 -B c1417_cube_identity.py   (SymPy)
"""
import sympy as sp

A0, A1, A2, Bm, B0, B1, C0, C1, C2 = sp.symbols('A0 A1 A2 Bm B0 B1 C0 C1 C2')
pts = {  # offset: (A index, B index, C index) relative to (i, j, i+j)
    (0, 0): (A0, B0, C0), (0, 1): (A0, B1, C1), (1, -1): (A1, Bm, C0),
    (1, 1): (A1, B1, C2), (2, -1): (A2, Bm, C1), (2, 0): (A2, B0, C2)}
sign = {(0, 0): -1, (0, 1): 1, (1, -1): 1, (1, 1): -1, (2, -1): -1, (2, 0): 1}
f = {k: sum(v) for k, v in pts.items()}
# sanity: D annihilates f itself
assert sp.expand(sum(sign[k] * f[k] for k in f)) == 0
num = sp.together(sum(sign[k] / f[k] for k in f))
n, d = sp.fraction(num)
n = sp.expand(n)
print("numerator degree", sp.Poly(n).total_degree(), "terms", len(n.as_ordered_terms()))
fac = sp.factor_list(n)
print("content", fac[0])
for g, e in fac[1]:
    print("factor deg", sp.Poly(g).total_degree(), "mult", e, "terms", len(g.as_ordered_terms()))
    if len(g.as_ordered_terms()) < 40:
        print("   ", g)
