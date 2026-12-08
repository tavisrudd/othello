from itertools import product
from math import prod
from pathlib import Path
import json
import sympy as S
from rank_bounds import primes, mul, inv, norm, valunit, real_positive
A,h,u,q,R,d,x=S.symbols('a h u q R d x'); red=lambda f:S.rem(S.expand(f),A**3-2,A)
N=lambda f:S.resultant(A**3-2,red(f),A)
g=9*A**2-6*A-8; gamma=36*g/5; theta=-172-114*A-108*A**2; delta=-7+26*A-8*A**2
f=lambda x:x**3+516*x**2+14880*x+384400
C=lambda x:25*x**3+4320*x**2+668736*x+5785344
Q=25*h**6+4320*h**5+670761*h**4+6018624*h**3+18110547*h**2+3149280*h+492075
assert red(f(theta))==0 and red(theta*gamma-4464)==0 and red(C(gamma))==0
assert red(-theta-delta*(2+2*A+A**2)**2)==0
assert N(delta)==155**2 and N(g)==-620 and N(h*h-gamma*h+27)==Q/25
assert S.expand(h**3*C(h+27/h)-Q)==0
assert N(gamma**2-108)!=0 and N(gamma)!=0
# direct identity for genus-one target after substituting R^2
xx=-75*d*d*q*q; yy2=(S.Rational(125,2)*d*d*gamma*q)**2*(1-108*(1-d*q*q)**2/gamma**2)
# xy^2 identity exact in the cubic field
assert red(S.cancel(yy2-xx*(xx**2+150*d*xx+225*d*d*(25-12*g*g))))==0
# every prime generator has correct norm, residual factor is irreducible, and factors exhaust residue primes
for name,p,F,pi in primes:
    monic=sum(co*A**i for i,co in enumerate(F)); assert S.Poly(monic,A,modulus=p).is_irreducible
    expr=sum(co*A**i for i,co in enumerate(pi)); assert abs(N(expr))==p**(len(F)-1)
    assert S.rem(expr,monic,A,domain=S.GF(p))==0
for p in {pr[1] for pr in primes}:
    facs={S.Poly(z,A,modulus=p).monic().as_expr() for z,_ in S.factor_list(A**3-2,modulus=p)[1]}
    assert facs=={S.Poly(sum(co*A**i for i,co in enumerate(F)),A,modulus=p).monic().as_expr() for _,pp,F,_ in primes if pp==p}
for a in product(range(-3,4),repeat=3):
    if a!=(0,0,0):
        assert mul(a,inv(a))==(1,0,0)
        assert norm(a)==N(sum(c*A**i for i,c in enumerate(a)))
assert real_positive((-7,26,-8))
out={'theta':str(theta),'gamma':str(gamma),'delta':str(delta),'norm_delta':int(N(delta)),'norm_gamma_squared_minus_108':str(N(gamma**2-108)),'model_identity':'passed','prime_factorization_and_generators':'passed','field_arithmetic_342_samples':'passed','norm_and_recovery_identities':'passed'}
print(json.dumps(out,indent=2)); Path('results/cover_descent.json').write_text(json.dumps(out,indent=2))
