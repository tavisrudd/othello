#!/usr/bin/env python3
from itertools import permutations
import json
import sympy as S


def mul(a,b):return tuple(a[b[i]] for i in range(len(a)))

def inv(a):return tuple(a.index(i) for i in range(len(a)))

def parity(a):return sum(a[i]>a[j] for i in range(len(a)) for j in range(i+1,len(a)))%2

def order(a):
    e=tuple(range(len(a)));b=a;k=1
    while b!=e:b=mul(a,b);k+=1
    return k


def main():
    G=[a for a in permutations(range(5)) if not parity(a)]
    g=(1,2,3,4,0)
    cl={mul(mul(a,g),inv(a)) for a in G}
    cl2={mul(a,a) for a in cl}
    assert len(cl)==len(cl2)==12 and not cl&cl2
    basis=sorted({min(a,inv(a)) for a in cl})
    assert len(basis)==6
    def adjacency_matrix(xs):
        # Rauschning–Slodowy: two order-five elements adjacent iff product has order three.
        return S.Matrix(6,6,lambda i,j: int(order(mul(xs[i],xs[j]))==3)-int(order(mul(xs[i],inv(xs[j])))==3))
    B=adjacency_matrix(basis);B2=adjacency_matrix([mul(a,a) for a in basis]);I=S.eye(6)
    assert B==B.T and B*B==5*I
    assert B2==-B
    # Transport by all A5 conjugations acts as signed permutations in this basis.
    for h in G:
        T=S.zeros(6)
        for j,a in enumerate(basis):
            b=mul(mul(h,a),inv(h));rep=min(b,inv(b));i=basis.index(rep)
            T[i,j]=1 if rep==b else -1
        assert T*B==B*T
    print(json.dumps({'basis_permutations_zero_based':basis,'B':B.tolist(),'squaring_transport_B':B2.tolist(),'B_squared_equals_5I':True,'all_60_conjugations_commute':True,'squaring_exchanges_B_and_minus_B':True},indent=2,default=int))

if __name__=='__main__':main()
