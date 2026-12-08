#!/usr/bin/env python3
import argparse
import csv
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def det(rows):
    a = [list(map(Fraction, row)) for row in rows]
    value = Fraction(1)
    for i in range(len(a)):
        pivot = next((j for j in range(i, len(a)) if a[j][i]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            value = -value
        v = a[i][i]
        value *= v
        for j in range(i + 1, len(a)):
            s = a[j][i] / v
            for k in range(i + 1, len(a)):
                a[j][k] -= s * a[i][k]
    return value


def count_curve(p, a2, a4, a6):
    squares = [0] * p
    for y in range(p):
        squares[y*y % p] += 1
    return 1 + sum(squares[(x**3+a2*x*x+a4*x+a6) % p] for x in range(p))


def matmul(a, b, p):
    x,y,z,w = a
    r,s,t,u = b
    return ((x*r+y*t)%p,(x*s+y*u)%p,(z*r+w*t)%p,(z*s+w*u)%p)


def rank_mod(rows, p):
    a = [list(x % p for x in row) for row in rows]
    r = 0
    for j in range(len(a[0])):
        i = next((i for i in range(r,len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[r],a[i] = a[i],a[r]
        s = pow(a[r][j],-1,p)
        a[r] = [x*s%p for x in a[r]]
        for i in range(r+1,len(a)):
            t = a[i][j]
            a[i] = [(x-t*y)%p for x,y in zip(a[i],a[r])]
        r += 1
        if r == len(a):
            break
    return r


def borel_checks():
    counts = {str(p):count_curve(p,-1,3,1) for p in (7,13,23)}
    check(counts == {'7':10,'13':18,'23':21}, 'E-prime point counts')
    counts_e = {str(p):count_curve(p,-1,-77,289) for p in (7,13,23)}
    check(counts_e == counts, 'isogenous point counts')
    roots = [x for x in range(13) if (3*x**4-4*x**3+18*x*x+12*x-13)%13 == 0]
    check(roots == [0,5,6,12], '3-division polynomial mod 13')
    borel = [(a,b,0,d) for a,d in itertools.product((1,2),repeat=2) for b in range(3)]
    candidates = [(a,b,c,d) for a,b,c,d in itertools.product(range(3),repeat=4)
                  if (a+d)%3 == 1 and (a*d-b*c)%3 == 2]
    ranks = []
    for A in candidates:
        orbit = [matmul(matmul(g,A,3),(pow(g[0],-1,3),(-g[1]*pow(g[0]*g[3],-1,3))%3,0,pow(g[3],-1,3)),3) for g in borel]
        ranks.append(rank_mod(orbit,3))
    check(len(candidates)==6 and set(ranks)=={4}, 'Borel conjugation spans M2(F3)')
    return {'E_prime_counts':counts,'E_counts':counts_e,'division_polynomial_roots_mod_13':roots,
            'possible_F13_minus_I_over_3':len(candidates),'conjugation_span_ranks':ranks}


class F529:
    p = 23
    q = 529
    @staticmethod
    def add(x,y):
        return ((x%23+y%23)%23)+23*((x//23+y//23)%23)
    @staticmethod
    def neg(x):
        return (-x%23)+23*(-(x//23)%23)
    @staticmethod
    def mul(x,y):
        a,b,c,d=x%23,x//23,y%23,y//23
        return (a*c-b*d)%23+23*((a*d+b*c)%23)
    @classmethod
    def pow(cls,x,n):
        r=1
        while n:
            if n&1:r=cls.mul(r,x)
            x=cls.mul(x,x)
            n>>=1
        return r
    @classmethod
    def div(cls,x,y):
        check(y!=0,'division by zero')
        return cls.mul(x,cls.pow(y,527))
    @classmethod
    def const(cls,x):return x%23
    @classmethod
    def sum(cls,*xs):
        r=0
        for x in xs:r=cls.add(r,x)
        return r
    @classmethod
    def prod(cls,*xs):
        r=1
        for x in xs:r=cls.mul(r,x)
        return r
    @staticmethod
    def pair(x):return [x%23,x//23]


def local_checks():
    F=F529
    add,mul,pow_,c=F.add,F.mul,F.pow,F.const
    check(pow_(23,2)==22,'i squared')
    check(all(F.pow(x,528)==1 for x in range(1,529)), 'finite field multiplicative group')
    squares=[0]*529
    for y in range(529):squares[mul(y,y)]+=1
    def coeff(t):
        d=add(t,c(-5))
        A=F.prod(c(-27),pow_(d,2),add(t,c(3)),add(t,c(27)))
        B=F.prod(c(54),pow_(d,3),add(t,c(27)),F.sum(pow_(t,2),mul(c(18),t),c(-27)))
        check(F.sum(mul(c(4),pow_(A,3)),mul(c(27),pow_(B,2)))!=0,'singular root model')
        return A,B
    def points(t, extension):
        A,B=coeff(t)
        if not extension:
            check(A<23 and B<23,'rational model')
            return count_curve(23,0,A,B)
        return 1+sum(squares[F.sum(pow_(x,3),mul(A,x),B)] for x in range(529))
    rows=[]
    expected={9:(1,1,7,12,567),1:(13,9,6,16,493),13:(9,3,7,3,493)}
    for t in (9,1,13):
        j=F.div(mul(add(t,c(27)),pow_(add(t,c(3)),3)),t)
        roots=[x for x in range(529) if mul(add(x,c(27)),pow_(add(x,c(243)),3))==mul(j,pow_(x,3))]
        fricke=F.div(c(729),t)
        check(fricke in roots and len(roots)==4,'quartic roots')
        forward=[x for x in roots if x!=fricke]
        r,a,b,fr,pts=expected[t]
        check(set(forward)=={r,a+23*b,a+23*(23-b)} and fricke==fr,'forward roots')
        check(all(points(x,True)==pts for x in forward if x>=23),'sibling counts')
        rows.append({'t':t,'forward_roots':[F.pair(x) for x in forward],'fricke':fricke,
                     'rational_points':points(r,False),'sibling_points_F529':pts,
                     'sibling_trace_F529':530-pts,'transport_sign':(530-pts)//(-37)})
    check([points(t,False) for t in (9,1,13)]==[21,21,27],'root model counts')
    check([r['transport_sign'] for r in rows]==[1,-1,-1],'sibling signs')
    return {'root_model_counts':{str(t):points(t,False) for t in (9,1,13)},'steps':rows}


def sym_matrix(a,q,n):
    # Companion matrix [[0,-q],[1,a]] acting on homogeneous monomials.
    return [[(math.comb(j,i-(n-j))*(-q)**(j-(i-(n-j)))*a**(i-(n-j))
              if 0<=i-(n-j)<=j else 0) for j in range(n+1)] for i in range(n+1)]


def valuation(n,p):
    check(n!=0,'valuation of zero')
    v=0
    while n%p==0:n//=p;v+=1
    return v


def frobenius_checks():
    rows=[]
    for a in (3,-3):
        q=23;n=5;l=7
        M=sym_matrix(a,q,n)
        A=[[q*q*(i==j)-M[i][j] for j in range(6)] for i in range(6)]
        D=det(A)
        check(D.denominator==1 and D!=0,'integer determinant')
        v=valuation(D.numerator,l)
        nullity=6-rank_mod(A,l)
        roots=[x for x in range(l) if (x*x-a*x+q)%l==0]
        eig=sorted(pow(roots[0],5-j,l)*pow(roots[1],j,l)*pow(q*q,-1,l)%l for j in range(6))
        check(eig.count(1)==nullity,'residual eigenvalues and rank')
        rows.append({'trace':a,'det_q2I_minus_Sym5':int(D),'v7_det':v,'nullity_mod7':nullity,'eigenvalues_mod7':eig})
    check(rows[0]['nullity_mod7']==2 and rows[1]['nullity_mod7']==0,'local residual comparison')
    return rows


def path_checks(max_n):
    rows=[]
    for n in range(1,max_n+1):
        q=3**n
        # Enumerate normalized matrices and count distinct induced permutations.
        seen=set()
        units=[d for d in range(q) if d%3]
        for b in range(q//3):
            inv=[pow((1+3*b*x)%q,-1,q) for x in range(q)]
            for d in units:
                dx=[d*x for x in range(q)]
                for c in range(q):
                    perm=tuple((c+y)*z%q for y,z in zip(dx,inv))
                    seen.add(bytes(perm) if q<=256 else perm)
        expected=2*3**(3*n-2)
        check(len(seen)==expected,'path group order')
        decode=lambda s:tuple(s)
        check(all(len(set(decode(s)))==q for s in seen),'permutation bijectivity')
        stabilizer=sum(s[0]==0 for s in seen)
        check(stabilizer*q==expected,'orbit-stabilizer')
        if n>1:
            prev=q//3
            reductions={tuple(s[x]%prev for x in range(prev)) for s in seen}
            check(len(reductions)==2*3**(3*(n-1)-2),'reduction surjectivity')
            check(len(seen)//len(reductions)==27,'relative degree')
        rows.append({'depth':n,'paths':q,'permutations':len(seen),'stabilizer':stabilizer})
    return rows


def xor_rank(xs):
    pivots={}
    for x in xs:
        while x:
            b=x.bit_length()-1
            if b not in pivots:pivots[b]=x;break
            x^=pivots[b]
    return len(pivots)


def kummer_model_checks(max_n=6):
    rows=[]
    for n in range(1,max_n+1):
        q=3**n;h=q//3
        # F2[X]/Phi_(3^n), using bit-polynomial representation.
        phi=(1<<(2*h))|(1<<h)|1
        x=1;orbit=[]
        for _ in range(q):
            orbit.append(x)
            x<<=1
            if x.bit_length()-1>=2*h:x^=phi
        order=1;u=2%q
        while u!=1:u=u*2%q;order+=1
        check(order==2*h and len(set(orbit))==q and x==1,'primitive cyclotomic orbit')
        check(xor_rank(orbit)==2*h,'Kummer minimum model rank')
        rows.append({'depth':n,'orbit':q,'order_of_2_mod_3n':order,'rank_of_minimum_model':2*h})
    return rows


def tower_rows(max_n=18):
    rows=[]
    for n in range(3,max_n+1,3):
        d=sum(3**m for m in range(3,n+1,3))
        check(d==27*(27**(n//3)-1)//26,'geometric sum')
        s=2*3**(3*n-2)
        rows.append({'depth':n,'path_field_degree':3**n,'normal_closure_degree':s,
                     'distinct_twists_lower_bound':d,'selmer_rank_lower_bound':1+d,
                     'kummer_rank_lower_bound':2*d//3,'kummer_rank_upper_bound':d})
    return rows


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--max-path-depth',type=int,choices=range(1,5),default=4)
    parser.add_argument('--out',type=Path,default=Path(__file__).resolve().parent/'results')
    args=parser.parse_args()
    report={'borel':borel_checks(),'local':local_checks(),'frobenius':frobenius_checks(),
            'path_groups':path_checks(args.max_path_depth),'kummer_models':kummer_model_checks(),'tower':tower_rows()}
    args.out.mkdir(parents=True,exist_ok=True)
    (args.out/'checks.json').write_text(json.dumps(report,indent=2)+'\n')
    with (args.out/'tower_bounds.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(report['tower'][0]))
        writer.writeheader();writer.writerows(report['tower'])
    for name,data in report.items():
        print(f'PASS {name}: {json.dumps(data,separators=(",",":"))}')
    print('All checks passed. These are finite checks, not a replay of the geometric seed detector.')

if __name__=='__main__':main()
