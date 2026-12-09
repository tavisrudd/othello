import sys; sys.path.insert(0,'.')
from model import *
r=sp.sqrt(5)
for eps in (1,-1):
    P=(sp.eye(6)+eps*S/r)/2
    hx=sum(sp.radsimp(sp.Matrix(3,3,lambda a,b:P[T[a],T[b]]).det())*x[T[0]]*x[T[1]]*x[T[2]] for T in TRIPLES)
    hP=restrict(hx); tg=restrict(eps*r*s6+3*c6)
    m=tg.monoms()[0]; lam=sp.radsimp(hP.coeff_monomial(m)/tg.coeff_monomial(m))
    diff=restrict(sp.expand(hx-lam*(eps*r*s6+3*c6)))
    print("eps=%+d lambda=%s residual zero: %s"%(eps,sp.nsimplify(lam),all(sp.radsimp(cf)==0 for cf in diff.coeffs())))
    # det(P_T) by sigma
    print("   det(P_T) values:",{sigma(T):sp.radsimp(sp.Matrix(3,3,lambda a,b:P[T[a],T[b]]).det()) for T in TRIPLES})
