"""Arithmetic of the preregistered comparison; no analytic inputs at u=3."""
from fractions import Fraction
from math import isqrt, prod
from pathlib import Path
import runpy
import json

here = Path(__file__).resolve().parent
root = here.parents[2]
minors = runpy.run_path(str(root / "papers/sym5-fano-heights/verification/arithmetic/tate-minors.py"))
p = 19
A = minors["A"]   # translation by 3 on the quintic monomials
assert pow(12, 6, p) == 1
# For coefficient 3 the unit is a cube; for other coefficient primes
# dividing the inertia index the tame translation by 3 is a unit step.
F = [[(p**(5-i)-p**3) * int(i == j) for j in range(5)] for i in range(5)]
fixed = minors["index"]([a + f for a, f in zip(A,F)])
print("Tate valuation 3, unit residue 12, cube roots", [x for x in range(p) if x**3 % p == 12])
print("inertia determinant, fixed torsion, c19", abs(minors["det"](A)), fixed, Fraction(fixed,p**3))
# The published detector works in residues 2 and 6; also inspect the
# residue 4 before concluding that these are the first two target primes.
counts = dict(json.loads((here / "counts.json").read_text()))
eligible = [q for q,n in sorted(counts.items()) if n % 7 == 0 and n % 49 and q % 7 in (2,4,6)]
assert eligible[:2] == [349,359]
print("first two eligible split primes", [(q,counts[q]) for q in eligible[:2]])
for q,order in sorted(counts.items()):
    if q == 7:
        continue
    t = [2, q+1-order]
    for j in range(2,6):
        t.append(t[1]*t[-1] - q*t[-2])
    value = prod(1-q**j*t[5-2*j]*pow(q,-2,7)+q for j in range(3)) % 7
    if value:
        print("first split good prime with det(1-Fr) nonzero mod 7: prime, trace, det", q,t[1],value)
        break
else:
    raise AssertionError("missing torsion exclusion")
q_seed, q_real = Fraction(1, 2**13*11**3), Fraction(405,29**3)
t_seed, t_real = Fraction(1620,11**3), Fraction(3240,29**3)
h_minus = q_seed*9**2/t_seed
h_plus = q_real*3**2/t_real
t_new = 2**6*Fraction(fixed,19**3)
star = h_minus*t_new/3**2
print("fitted residuals negative, positive", h_minus, h_plus)
print("tame factors product at u=3", t_new)
print("registered lower control, principal, upper control", star/4, star, 4*star)
print("rival omitting new tame additive 2-part", star/64)

previous_N, new_N = 317499070821433344, 1060954137691780755456
M = 14600000000
scaled = isqrt(M*M*new_N//previous_N)
print("reference cutoff at equal M/sqrt(N), rounded down", scaled)
print("extrapolated value/check hours at constant throughput, rounded down",
      (3235*scaled)//(3600*M), (7788*scaled)//(3600*M))
