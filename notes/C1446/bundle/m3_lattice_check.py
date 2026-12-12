# C1446: the two CM points of the U+<6> family carrying T = <6>+<12>, with the primitive norm-12 vector and
# its period in units of the marked torus period Phi0 (Astra's factor of two).  Basis delta, delta', gamma:
# delta.delta'=1, gamma^2=6; omega = Phi0*(delta' + tau*gamma - 3 tau^2 delta); <delta,omega>=Phi0.
# usage: uv run --with sympy python m3_lattice_check.py
from sympy import *
G=Matrix([[0,1,0],[1,0,0],[0,0,6]])
def run(name,tau):
    om=Matrix([-3*tau**2,1,tau])            # coordinates (delta, delta', gamma)
    assert simplify((om.T*G*om)[0])==0
    # algebraic class v=(a,b,c): <v,omega>=0
    best=None
    for a in range(-8,9):
        for b in range(-8,9):
            for c in range(-3,4):
                v=Matrix([a,b,c])
                if (a,b,c)!=(0,0,0) and simplify((v.T*G*om)[0])==0 and igcd(a,b,c)==1 and (best is None): best=v
    v=best; print(name,'v =',list(v),'v^2 =',(v.T*G*v)[0])
    K=(v.T*G).nullspace(); 
    # integer basis of v-perp
    from sympy.matrices.normalforms import smith_normal_form
    cands=[Matrix([a,b,c]) for a in range(-8,9) for b in range(-8,9) for c in range(-2,3) if (Matrix([a,b,c]).T*G*v)[0]==0 and (a,b,c)!=(0,0,0)]
    n12=[x for x in cands if (x.T*G*x)[0]==12 and igcd(*x)==1]; n6=[x for x in cands if (x.T*G*x)[0]==6 and igcd(*x)==1]
    e2=n12[0]; e1=n6[0]
    print('   norm-6 vectors',[list(x) for x in n6],' norm-12 vectors',[list(x) for x in n12],' e1.e2 =',(e1.T*G*e2)[0])
    print('   p2/Phi0 =',simplify((e2.T*G*om)[0]),'  p1/Phi0 =',simplify((e1.T*G*om)[0]))
run('tau = i*sqrt2 ',I*sqrt(2)); run('tau = i/sqrt2 ',I/sqrt(2))
