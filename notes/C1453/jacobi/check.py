#!/usr/bin/env python3
"""Exact finite checks; emit canonical JSON or compare it to the certificate."""
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path
import json, sys

ROOT = Path(__file__).resolve().parent
N = 8
K = 40
mom = [F(comb(2*j, j), 4**j) for j in range(2*K+2)]

def inner(p, q):
    return sum((a*b*mom[i+j] for i,a in enumerate(p) for j,b in enumerate(q)), F(0))

def solve(a, b):
    a = [row[:] + [v] for row,v in zip(a,b)]
    n = len(a)
    for k in range(n):
        assert a[k][k] != 0
        x = a[k][k]
        a[k] = [v/x for v in a[k]]
        for i in range(n):
            if i != k:
                x = a[i][k]
                a[i] = [u-x*v for u,v in zip(a[i],a[k])]
    return [r[-1] for r in a]

def hankel_poly(n):
    return solve([[mom[i+j] for j in range(n)] for i in range(n)],
                 [-mom[n+i] for i in range(n)]) + [F(1)]

def recurrence():
    prev, cur, normprev = [], [F(1)], None
    polys, alphas, betas, norms = [], [], [], []
    for n in range(N+1):
        norm = inner(cur,cur)
        assert norm > 0 and cur == hankel_poly(n)
        alpha = inner([F(0)]+cur,cur)/norm
        beta = norm/normprev if n else F(0)
        polys.append(cur); norms.append(norm); alphas.append(alpha); betas.append(beta)
        nxt = [F(0)]+cur+[F(0)]
        for i,c in enumerate(cur): nxt[i] -= alpha*c
        for i,c in enumerate(prev): nxt[i] -= beta*c
        while nxt and nxt[-1] == 0: nxt.pop()
        prev,cur,normprev = cur,nxt,norm
    return polys, alphas, betas, norms

def positive_support(m, alpha, beta):
    # Similar symmetric Jacobi matrix has squared off-diagonals beta[j].
    # LDL pivots certify J and I-J are positive definite, without square roots.
    for sign in (1, -1):
        pivot = alpha[0] if sign == 1 else 1-alpha[0]
        assert pivot > 0
        for j in range(1,m):
            pivot = (alpha[j] if sign == 1 else 1-alpha[j])-beta[j]/pivot
            assert pivot > 0

def matrix_moments(m, alpha, beta):
    # Columns represent multiplication by h in the monic polynomial basis.
    v = [F(1)] + [F(0)]*(m-1)
    result = []
    for k in range(2*K+2):
        result.append(v[0])
        w = [F(0)]*m
        for j in range(m):
            w[j] += alpha[j]*v[j]
            if j+1 < m: w[j+1] += v[j]
            if j: w[j-1] += beta[j]*v[j]
        v = w
    return result

def s(x): return str(x)
def main():
    polys, alpha, beta, norms = recurrence()
    assert all(x == F(1,2) for x in alpha)
    assert beta[1] == F(1,8) and all(x == F(1,16) for x in beta[2:])
    rows=[]
    for m in range(1,N+1):
        positive_support(m,alpha,beta)
        q = matrix_moments(m,alpha,beta)
        assert q[:2*m] == mom[:2*m]
        miss = mom[2*m]-q[2*m]
        assert miss == norms[m] == F(1,2**(4*m-1))
        comparisons=[]
        for t in (1,2,4):
            # Error enclosure of the quadrature using a degree-K series in h.
            d = sum(((-1)**j * F(t**(2*j),factorial(2*j))*(mom[j]-q[j]) for j in range(K+1)),F(0))
            r = 2*F(t**(2*K+2),factorial(2*K+2))
            low, high = max(F(0),abs(d)-r), abs(d)+r
            bound = 2*F(t**(4*m),factorial(4*m))
            # Exact error enclosure of degree-(2m-1) Taylor amplitude.
            td = sum(((-1)**j * F(t**(2*j),factorial(2*j))*mom[j] for j in range(2*m,K+1)),F(0))
            tr = F(t**(2*K+2),factorial(2*K+2))
            tl, th = max(F(0),abs(td)-tr), abs(td)+tr
            taybound = F(t**(4*m),factorial(4*m))
            assert high <= bound and th <= taybound
            comparisons.append({'T':t,'quadrature_error_lower':s(low),'quadrature_error_upper':s(high),
                'packet_bound':s(bound),'taylor_error_lower':s(tl),'taylor_error_upper':s(th),
                'taylor_bound':s(taybound),'quadrature_better_certified':high < tl})
        rows.append({'M':m,'monic_norm':s(norms[m]),'first_missed_moment':s(miss),
                     'matched_degrees':[0,2*m-1],'comparisons':comparisons})
    # A rank-one moment perturbation: m_16 lowered just past the Schur complement.
    p = polys[8]
    delta = norms[8]*2
    assert p[-1] == 1 and inner(p,p)-delta == -norms[8]
    # Smaller leading Hankel block remains positive: orthogonal norms 0..7.
    assert all(x>0 for x in norms[:8])
    result={'schema':'c1453-jacobi-v1','measure':'two equal normalized phasor weights, H=cos(theta/2)^2',
        'moment_formula':'binomial(2j,j)/4^j','alpha':[s(x) for x in alpha[:8]],
        'beta':[s(x) for x in beta[1:8]],'series_degree':K,'rows':rows,
        'perturbation':{'moment_index':16,'delta_subtracted':s(delta),
           'witness_coefficients_ascending':[s(x) for x in p],
           'perturbed_witness_square_integral':s(-norms[8]),
           'smaller_leading_block_positive':True}}
    data=json.dumps(result,sort_keys=True,indent=2)+'\n'
    if sys.argv[1:] == ['--check']:
        assert (ROOT/'certificate.json').read_text() == data
        print('certificate matches; all exact assertions passed')
    elif not sys.argv[1:]: print(data,end='')
    else: raise SystemExit('usage: check.py [--check]')
if __name__ == '__main__': main()
