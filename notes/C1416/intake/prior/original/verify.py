#!/usr/bin/env python3
"""Exact, standard-library checks for the Sym^7 research packet."""
from fractions import Fraction
from itertools import permutations, combinations
from math import gcd, prod, comb, factorial
import json

A2, A4, A6 = -1, -77, 289


def valuation(n, p):
    if not n:
        raise ValueError('zero')
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def legendre(n, p):
    a = pow(n % p, (p - 1) // 2, p)
    return -1 if a == p - 1 else a


def rhs(x):
    return x**3 + A2*x*x + A4*x + A6


def trace(p):
    return -sum(legendre(rhs(x), p) for x in range(p))


def add(P, Q, p):
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    u, v = Q
    if x == u and (y+v) % p == 0:
        return None
    if P == Q:
        m = (3*x*x + 2*A2*x + A4)*pow(2*y, -1, p) % p
    else:
        m = (v-y)*pow(u-x, -1, p) % p
    z = (m*m-A2-x-u) % p
    return z, (m*(x-z)-y) % p


def mul(n, P, p):
    R = None
    while n:
        if n & 1:
            R = add(R, P, p)
        P = add(P, P, p)
        n >>= 1
    return R


def power_sums(q, a, m=7):
    s = [2, a]
    for _ in range(2, m+1):
        s.append(a*s[-1]-q*s[-2])
    return s


def det_factors(q, a, sign, k=3):
    s = power_sums(q, a, 2*k+1)
    return [(q+1)*q**j + sign*s[2*j+1] for j in range(k+1)]


def det(q, a, sign, k=3):
    return Fraction(prod(det_factors(q,a,sign,k)), q**(k*(k+1)//2))


def local(p, ell):
    a = trace(p)
    roots = [x for x in range(ell) if (x*x-a*x+p)%ell==0]
    assert len(roots)==2 and 1 in roots
    alpha, beta = 1, next(x for x in roots if x!=1)
    ev = [pow(alpha,7-i,ell)*pow(beta,i,ell)*pow(p,-3,ell)%ell for i in range(8)]
    result = {'p':p, 'ell':ell, 'trace':a, 'E_order':p+1-a,
              'power_sums':power_sums(p,a),'roots':roots,'F_eigenvalues':ev,
              'plus_indices':[i for i,x in enumerate(ev) if x==1],
              'minus_indices':[i for i,x in enumerate(ev) if x==ell-1]}
    for sign,name in [(-1,'minus'),(1,'plus')]:
        d=det(p,a,sign)
        result['det_1_'+name+'_F']={'factors':det_factors(p,a,sign),
            'fraction':str(d), 'valuation':valuation(d.numerator,ell)-valuation(d.denominator,ell)}
    q=p*p; aq=a*a-2*p; d=det(q,aq,-1)
    assert d==det(p,a,1)*det(p,a,-1)
    result['quadratic']={'q':q,'trace':aq,'E_order':q+1-aq,'det_1_minus_F2':str(d),
        'valuation':valuation(d.numerator,ell)-valuation(d.denominator,ell),
        'F2_eigenvalues':[x*x%ell for x in ev],
        'graph_scalar_abs_mod_ell':pow(beta*beta-alpha*alpha,3,ell)*pow(comb(7,3),-1,ell)%ell}
    result['graph_scalar_abs_mod_ell']=pow(beta-alpha,3,ell)*pow(comb(7,3),-1,ell)%ell
    result['calibration_composite_abs_mod_ell']=pow(beta-alpha,6,ell)*pow(comb(7,3),-1,ell)%ell
    return result


def cubic(t,u):
    return u**3-(t**3+36*t*t+270*t)*u*u-(729*t*t+26244*t)*u-531441*t


def a_poly(t):
    return (t-5)*(t+3)*(t*t+18*t-27)


def b_poly(t):
    return (t-5)*(t+243)*(t*t-486*t-19683)


def return_path(p, max_depth=30):
    w=-729*pow(11,-1,p)%p
    paths={w:[w]}
    for _ in range(max_depth):
        paths={u:path+[u] for t,path in paths.items() for u in range(p) if cubic(t,u)%p==0}
        if w in paths:
            path=paths[w]
            ds=[a_poly(t)*b_poly(u)%p for t,u in zip(path,path[1:])]
            delta=prod(ds)%p
            derivs=[(3*u*u-2*(t**3+36*t*t+270*t)*u-(729*t*t+26244*t))%p for t,u in zip(path,path[1:])]
            return {'path':path,'depth':len(ds),'edge_squareclasses':ds,'delta':delta,
                    'legendre_delta':legendre(delta,p),'derivatives':derivs}
    return None


def sign(xs):
    return (-1)**sum(x>y for i,x in enumerate(xs) for y in xs[i+1:])


def canonical_matching(xs):
    j=xs[0]
    pairs=tuple(sorted(tuple(sorted(xs[i:i+2])) for i in (1,3,5)))
    return (j,pairs)


def matching_checks():
    groups={}
    for xs in permutations(range(7)):
        key=canonical_matching(xs)
        orient=(-1)**sum(xs[i]>xs[i+1] for i in (1,3,5))
        groups[key]=groups.get(key,0)+sign(xs)*orient
    assert len(groups)==105
    assert all(v==48*sign((j,)+tuple(x for pair in pairs for x in pair)) for (j,pairs),v in groups.items())
    # Pairing applied to the normalized symmetric word (four alpha, three beta).
    words=[tuple(int(i in beta) for i in range(7)) for beta in combinations(range(7),3)]
    contributing=[w for w in words if w[0]==0 and all(w[i]!=w[i+1] for i in (1,3,5))]
    assert len(words)==35 and len(contributing)==8
    return {'permutations':factorial(7),'matchings':len(groups),'per_matching':48,
            'symmetric_words':len(words),'surviving_words':len(contributing)}


def minimum_degree(n,r):
    if not 0<=r<=3**n:
        raise ValueError('r outside layer')
    if r==0:
        return 1
    if r==1:
        return 2*3**n
    s=1
    while 3**s<r:
        s+=1
    eps=int(r<=2*3**(s-1))
    return 2**(r+1)*3**(n+s-1+max(0,2*s-n-1-eps))


def optimal_checks():
    rows=[]
    for r in range(1,28):
        n=1
        while 3**n<r:
            n+=1
        d=minimum_degree(n,r)
        if r>=2:
            assert d<2**(r+1)*r**3
        rows.append({'r':r,'n':n,'degree':d,'rank_lower_bound_if_seed':r+1})
    for n in range(1,8):
        assert minimum_degree(n,3**n)==2*3**(3*n-2)*2**(3**n)
    return rows


def phi(n):
    return sum(gcd(x,n)==1 for x in range(1,n+1))


def modular_checks():
    M,N=384,4224
    D=[d for d in range(1,M+1) if M%d==0]
    mult=[phi(gcd(c,M//c)) for c in D]
    h1=(0,0,0,-1,0,0,1,1,0,0,-1,0,0,0,0,0)
    h2=(0,0,0,-1,0,1,1,-1,-1,0,0,2,0,-1,-1,1)
    def orders(r):
        assert sum(r)==0
        assert sum(d*x for d,x in zip(D,r))%24==0
        assert sum(M//d*x for d,x in zip(D,r))%24==0
        assert sum(valuation(d,2)*x for d,x in zip(D,r))%2==0
        assert sum(int(d%3==0)*x for d,x in zip(D,r))%2==0
        o=[sum(Fraction(M*gcd(c,d)**2*x,24*gcd(c*c,M)*d) for d,x in zip(D,r)) for c in D]
        assert all(x.denominator==1 for x in o)
        assert sum(x*m for x,m in zip(o,mult))==0
        return list(map(int,o))
    o1,o2=orders(h1),orders(h2)
    poles=[max(0,-11*x,-12*y) for x,y in zip(o1,o2)]
    d=sum(x*m for x,m in zip(poles,mult))
    mu=N*Fraction(3,2)*Fraction(4,3)*Fraction(12,11)
    cusps=sum(phi(gcd(c,N//c)) for c in range(1,N+1) if N%c==0)
    g=1+int(mu)//12-cusps//2
    assert (int(mu),cusps,g)==(9216,64,737)
    assert all((-11*x*x-1)%16 for x in range(16))
    assert d==287 and (o1[-1],o2[-1])==(-1,7)
    return {'M':M,'N':N,'index':int(mu),'cusps':cusps,'genus_X':g,'genus_quotient':(g+1)//2,
            'prym_dimension':(g-1)//2,'degeneracy_divisors':[d for d in range(1,25) if 24%d==0],
            'eta_divisors':D,'cusp_multiplicities':mult,'h1_exponents':h1,'h2_exponents':h2,
            'h1_orders':o1,'h2_orders':o2,'union_pole_orders':poles,'degree':d,
            'leading_q_orders':[-11,7,84],'rho':4*d-3*((g+1)//2)-12,
            'status':'eliminated by sheet-parity degree obstruction; not a nonvanishing candidate'}


def main():
    b2=4*A2; b4=2*A4; b6=4*A6; b8=4*A2*A6-A4*A4
    disc=-b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6
    c4=b2*b2-24*b4
    assert disc==-2**8*11**3 and c4==3712
    assert trace(3)==-1 and legendre(trace(3)**2-12,17)==-1
    assert trace(13)==-4 and legendre(trace(13)**2-52,31)==-1
    assert (11**2-rhs(8))%653==0 and mul(31,(8,11),653) is None
    assert legendre(468,653)==1
    assert (17**2-rhs(0))%43==0 and mul(17,(0,17),43) is None
    assert (3*8+A2)%11==1 and rhs(8)%11==0 and (3*8**2+2*A2*8+A4)%11==0
    l43=local(43,17); l653=local(653,31)
    assert l43['plus_indices']==[3] and l43['minus_indices']==[7]
    assert l43['det_1_minus_F']['valuation']==l43['det_1_plus_F']['valuation']==1
    assert l43['quadratic']['valuation']==2 and l43['quadratic']['E_order']==1836
    assert l43['calibration_composite_abs_mod_ell']==4
    assert l653['plus_indices']==[3] and l653['minus_indices']==[]
    assert l653['det_1_minus_F']['valuation']==1 and l653['quadratic']['valuation']==1
    paths={str(p):return_path(p) for p in (23,43,47,107,653)}
    assert paths['43']['path']==[8,8] and paths['43']['delta']==15
    assert legendre(8,43)==-1 and 12**2%43==15
    assert paths['653']['depth']==20 and paths['653']['legendre_delta']==1 and all(paths['653']['derivatives'])
    assert all(paths['43']['derivatives'])
    out={'curve':{'a2':A2,'a4':A4,'a6':A6,'discriminant':disc,'c4':c4,
                  'point_order_17':[0,17],'point_order_31_mod_653':[8,11],'traces':{str(p):trace(p) for p in (3,13,17,23,43,47,107,653)}},
         'local_43':l43,'local_653':l653,'paths':paths,'matching_checks':matching_checks(),
         'optimal_degrees_conditional':optimal_checks(),'modular_prym':modular_checks()}
    print(json.dumps(out,indent=2))

if __name__=='__main__':
    main()
