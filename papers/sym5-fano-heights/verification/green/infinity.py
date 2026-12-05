"""Regularized diagonal Green function in the coordinate s=1/u."""
from math import comb

from flint import acb, acb_poly, acb_series, arb

from chen import I, real_lift
from periods import BRANCH_LEADING, SCALE, cup, hodge_columns


def moving_connection(vector, a, b, c):
    result = [(5-2*k)*a*vector[k] for k in range(6)]
    for k in range(5):
        result[k+1] += (5-k)*b*vector[k]
        result[k] += (k+1)*c*vector[k+1]
    return result


def series(poly, precision):
    return acb_series(poly.coeffs(), prec=precision)


def shift(poly, coordinate):
    shifted = acb_poly([])
    for coefficient in reversed(poly.coeffs()):
        shifted = shifted*coordinate + coefficient
    return shifted


def regular_system(coeffs):
    s = acb_poly([0, 1])
    T, L = 1-5*s*s, 5-729*s*s
    M = L+27*T
    den = T*L*M
    a = (-acb(1)/12)*(T.derivative()*L*M+3*L.derivative()*T*M+2*M.derivative()*T*L)
    b = (-acb(SCALE**2)/18)*s
    c = (-acb(27*704**2)/(3*SCALE**4))*M*(L+243*T)*b
    f = (-acb(BRANCH_LEADING)/SCALE**5)*sum(
        coef*27**(5-i)*s**(10-2*i) for i,coef in enumerate(coeffs)
    )
    denominator = series(den, 5)
    A, B, C = [series(poly, 5)/denominator for poly in (a,b,c)]
    F = series(f, 5)/series(M, 5)
    zero = acb(0)
    g5 = [F[0]/5]+[zero]*5
    g3 = moving_connection(g5, A[1], B[1], C[1])
    g3[0] += F[2]
    g3 = [x/3 for x in g3]
    g1 = [x+y for x,y in zip(
        moving_connection(g3,A[1],B[1],C[1]),
        moving_connection(g5,A[3],B[3],C[3]),
    )]
    g1[0] += F[4]
    G = [acb_poly([x,0,y,0,z]) for x,y,z in zip(g5,g3,g1)]
    numerator = [
        den*(s*g.derivative()-5*g)+s*term
        for g,term in zip(G,moving_connection(G,a,b,c))
    ]
    numerator[0] += f*T*L
    assert all(poly[k].contains(0) for poly in numerator for k in range(6))
    # The recurrences prove the first six coefficients vanish identically.
    alpha = [acb_poly(poly.coeffs()[6:]) for poly in numerator]
    tate = (2*arb.pi()*I)**3
    cup23 = (8*arb.pi()*I)**5/10
    multiplier = 3*g1[2]**2*cup23/tate**2
    residue = multiplier*B[1]
    assert (residue+135000/(2*arb.pi()*I)).contains(0)
    u_numerator = multiplier*(acb_poly(b.coeffs()[1:])-B[1]*den)
    assert u_numerator[0].contains(0)
    U = acb_poly(u_numerator.coeffs()[1:])
    return den, (a,b,c), [poly*(1/tate) for poly in alpha], U, G


def evaluate_columns(p,q,r,w):
    columns=[]
    for k in range(6):
        columns.append([
            sum(comb(5-i,k-j)*comb(i,j)*p**(5-i-k+j)*q**(i-j)*r**(k-j)*w**j
                for j in range(max(0,k+i-5),min(k,i)+1))/comb(5,k)
            for i in range(6)
        ])
    return columns


def endpoint(periods, vector):
    return cup(vector,real_lift(vector,hodge_columns(*periods[0])))


def log_supplement(s):
    return -14580*abs(1-27*s**2).log()+82080*abs(1-5*s**2).log()
