#!/usr/bin/env python3
"""Independent full exterior-pairing computation and local target checks."""
from fractions import Fraction as F
from itertools import combinations,permutations
from pathlib import Path
from math import comb
import json
import numpy as np
import sympy as s
from verify_tensor import G,AVG,D,P2,P3,star,inverse,ext,echelon,sign,rows
OUT=Path(__file__).parent/'results';ell=17
I=tuple(range(6));pairs=list(combinations(range(10),2));coords=[a+tuple(5+j for j in b) for a in P3 for b in P2]
def invmat(A,l):
    n=len(A);M=np.concatenate([A%l,np.eye(n,dtype=np.int64)],axis=1)
    for j in range(n):
        k=next(k for k in range(j,n) if M[k,j]);M[[j,k]]=M[[k,j]];M[j]=M[j]*pow(int(M[j,j]),-1,l)%l
        for k in range(n):
            if k!=j:M[k]=(M[k]-M[k,j]*M[j])%l
    return M[:,n:]
def comp(a,b):return tuple(a[b[i]] for i in range(6))
def mat(q,l):
    B=np.eye(5,dtype=np.int64)+np.ones((5,5),dtype=np.int64);O=np.zeros((5,5),dtype=np.int64);J=np.block([[O,B],[-B,O]])
    P=np.array([[J[a,b]*J[c,d]-J[a,c]*J[b,d]+J[a,d]*J[b,c] for c,d in pairs] for a,b in pairs],dtype=np.int64)
    Pinv=invmat(P,l);assert np.array_equal(Pinv@P%l,np.eye(45,dtype=np.int64))
    E=[]
    for h in G:
        A=star(inverse(h));T=np.block([[A,O],[O,q*A]])
        E.append(np.array([[T[a,c]*T[b,d]-T[a,d]*T[b,c] for c,d in pairs] for a,b in pairs]))
    def cm(h):return (int(h==I)-(1+5*(sum(h[i]==i for i in range(6))-1))*pow(60,-1,l))%l
    W=np.array([[cm(comp(inverse(g),h)) for h in G] for g in G],dtype=np.int64)
    assert np.array_equal(W@W%l,W)
    tables=[]
    for k in range(5):
        tab=[]
        for i,ab in enumerate(pairs):
            for j,cd in enumerate(pairs):
                word=(k,)+ab+cd;key=tuple(sorted(word))
                if len(set(word))==5 and key in coords:tab.append((i,j,coords.index(key),sign(word)))
        tables.append(np.array(tab))
    basis=np.array(list(echelon(AVG,l).values()),dtype=np.int64)
    R=[]
    for w in W:
        op=sum(c*e for c,e in zip(w,E))%l;diag=Pinv@op.T%l
        for table in tables:
            i,j,k,sgn=table.T;v=np.zeros(100,dtype=np.int64);np.add.at(v,k,diag[i,j]*sgn);R.append(v@basis.T%l)
    R=np.array(R);target=D@basis.T%l
    ids=[]
    for i in range(len(R)):
        if len(echelon(R[ids+[i]],l))>len(ids):ids.append(i)
        if len(ids)==len(basis):break
    assert len(ids)==3
    coeff=target@invmat(R[ids],l)%l;assert np.array_equal(coeff@R[ids]%l,target)
    graph=np.zeros(100,dtype=np.int64)
    for g in permutations(range(5)):
        for a,b,c in [(g[0],g[1]+5,-1),(g[0]+5,g[1],q)]:
            for d,e,h in [(g[2],g[3]+5,-1),(g[2]+5,g[3],q)]:
                word=(a,b,d,e,g[4]);graph[coords.index(tuple(sorted(word)))]+=sign(g)*sign(word)*c*h
    graph=graph*pow(120,-1,l)%l
    assert np.array_equal(graph,(q-1)**2*pow(10,-1,l)*D%l)
    return {'q':q,'rank':len(ids),'row_indices':ids,'selected_permutations':[list(G[i//5]) for i in ids],'selected_star_coordinates':[i%5 for i in ids],'rows':R[ids].tolist(),'target':target.tolist(),'shuffle_coefficients':coeff.tolist(),'graph_factor':(q-1)**2*pow(10,-1,l)%l}
def g(t,u):return u**3-(t**3+36*t*t+270*t)*u*u-(729*t*t+26244*t)*u-531441*t

def local():
    w=F(-729,11);z=F(-11);a=g(w,w);b=g(z,z)
    assert a==F(127941742287360,161051) and b==3632640
    t=int(w.numerator*pow(w.denominator,-1,43)%43);assert t==8 and pow(t,21,43)==42
    roots=[i for i in range(43) if g(t,i)%43==0];assert roots==[5,8,18]
    # Frobenius on covariant Tate module in companion basis, exact Sym^5.
    X,Y=s.symbols('X Y');p=43;trace=10
    M=s.Matrix([[0,-p],[1,trace]])
    def sym5(M,p):
        return s.Matrix(6,6,lambda i,j:s.Poly(s.expand((M[0,0]*X+M[1,0]*Y)**(5-j)*(M[0,1]*X+M[1,1]*Y)**j),X,Y).coeff_monomial(X**(5-i)*Y**i))/p**2
    T=sym5(M,p);I6=s.eye(6);det1=s.factor((I6-T).det());det2=s.factor((I6-T*T).det());assert det1==s.Rational(7708578328,79507)
    def v17(d):return s.factorint(abs(int(s.numer(d)))).get(17,0)-s.factorint(abs(int(s.denom(d)))).get(17,0)
    assert v17(det1)==v17(det2)==1
    def mod(A):return np.array([[int(s.numer(x))*pow(int(s.denom(x)),-1,17)%17 for x in row] for row in A.tolist()],dtype=np.int64)
    assert len(echelon(mod(I6-T),17))==len(echelon(mod(I6-T*T),17))==5
    assert len(echelon(mod(s.eye(6)+T),17))==6
    # Independent point count on E=176c2 at 43 (isomorphic root).
    n=1+sum((y*y-x**3+x*x+77*x-289)%43==0 for x in range(43) for y in range(43));assert n==34
    # unique prime for same-parameter return (excluding 2,3,5,11).
    return {'w_return_numerator_factors':s.factorint(a.numerator),'z_return_factors':s.factorint(int(b)),'roots':roots,'marking_nonsplit':True,'p':p,'trace':trace,'E_Fp':n,'E_Fp2':(p+1-trace)*(p+1+trace),'det_F':str(det1),'det_F2':str(det2),'v17_det':1,'local_dimension_mod17':1,'Fplus1_invertible':True}
if __name__=='__main__':
    L=local();print('PASS exact period-one and local determinant checks:',L,flush=True)
    rs=[mat(q,17) for q in (43%17,43**2%17)]
    print('PASS independent full 45x45 inverse pairing, both Frobenius residues:',rs,flush=True)
    (OUT/'local.json').write_text(json.dumps({'local':L,'literal_tensor':rs},indent=2)+'\n')
