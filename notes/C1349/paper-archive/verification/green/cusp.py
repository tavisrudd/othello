"""Regularized type-II chart and its equianharmonic starting periods."""
from fractions import Fraction

from flint import acb, acb_poly, arb

from chen import I
from infinity import moving_connection, series
from periods import BRANCH_LEADING, SCALE


def gauge(coeffs):
    r=acb_poly([0,1]); p=acb(arb(27).sqrt())
    v=2*p*r**6+r**12; u=p+r**6
    T=22+v; L=-594+5*v; M0=32*(2*p+r**6); D=T*L*M0
    aN=(-acb(1)/6)*u*(L*r**6*M0+15*T*r**6*M0+64*T*L)
    a0=D+6*aN
    # D0(0)=64 p T(0)L(0), while 6aN(0)=−64 p T(0)L(0).
    assert a0[0].contains(0)
    a=acb_poly(a0.coeffs()[1:])
    b=(acb(SCALE**2)/3)*r*u
    cN0=(-acb(27*704**2)/(3*SCALE**4))*(acb(SCALE**2)/18)*M0*(L+243*T)*u
    c=6*r**3*cN0
    pp=sum(coef*(u**2*(acb(1)/27))**i for i,coef in enumerate(coeffs))
    source=(6*acb(BRANCH_LEADING)*27**5/acb(SCALE)**5)*u*pp*T*L
    A,B,C=[series(q,5)/series(D,5) for q in (a,b,c)]
    F=series(source,5)/series(D,5)
    zero=acb(0); g5=[F[0]/5]+[zero]*5
    g3=[v/3 for v in moving_connection(g5,A[1],B[1],C[1])];g3[0]+=F[2]/3
    g1=[x+y for x,y in zip(moving_connection(g3,A[1],B[1],C[1]),moving_connection(g5,A[3],B[3],C[3]))];g1[0]+=F[4]
    G=[acb_poly([x,0,y,0,z]) for x,y,z in zip(g5,g3,g1)]
    nums=[D*(r*g.derivative()-5*g)+r*q for g,q in zip(G,moving_connection(G,a,b,c))]; nums[0]+=source
    # Formally r*g'−5g and the three recurrences cancel coefficients
    # 0,2,4; parity cancels 1,3,5.  Interval checks are only guards.
    assert all(q[k].contains(0) for q in nums for k in range(6))
    tate=(2*arb.pi()*I)**3;cup23=(8*arb.pi()*I)**5/10
    alpha=[acb_poly(q.coeffs()[6:])*(1/tate) for q in nums]
    multiplier=3*g1[2]**2*cup23/tate**2
    residue=multiplier*B[1]
    # Exact algebraic principal part, independent of interval overlap.
    b1=Fraction(-15625,39204); f0=Fraction(770301940419,6103515625)
    g12=Fraction(4,3)*f0*b1*b1
    assert g12 == Fraction(2673,100)
    assert Fraction(1536,5)*g12*g12*b1 == -87480
    def contains_fraction(x,q):
        return (x-acb(q.numerator)/q.denominator).contains(0)
    assert contains_fraction(B[1],b1) and contains_fraction(F[0],f0)
    assert contains_fraction(g1[2],g12)
    print('gauge residue:',residue.str(20),flush=True)
    print('expected residue:',(-6*14580/(2*arb.pi()*I)).str(20),flush=True)
    assert (residue+6*14580/(2*arb.pi()*I)).contains(0)
    num=multiplier*(acb_poly(b.coeffs()[1:])-B[1]*D)
    # B[1] is the constant coefficient of b/r/D, so this coefficient
    # vanishes identically before interval evaluation.
    assert num[0].contains(0)
    U=acb_poly(num.coeffs()[1:])
    return D,(a,b,c),alpha,U,G


def equianharmonic():
    p=arb(27).sqrt();T=arb(22);L=arb(-594);M0=64*p
    B=54*arb(-704)**3*M0*(L*L-486*L*T-19683*T*T)/1000**6
    assert B>0
    e1=acb(-B.root(3));zeta=acb(-arb(1)/2,arb(3).sqrt()/2)
    e2=e1*zeta;e3=e1*zeta.conjugate();span=(e1-e3).sqrt();m=(e2-e3)/(e1-e3)
    w1=m.elliptic_k()/span;w3=I*(1-m).elliptic_k()/span
    eta1=span*m.elliptic_e()-e1*w1;eta3=(eta1*w3-I*arb.pi()/2)/w1
    out=[[4*w1,4*w3],[-4*eta1,-4*eta3]]
    assert ((out[0][0]*out[1][1]-out[0][1]*out[1][0])-8*arb.pi()*I).contains(0)
    return out
