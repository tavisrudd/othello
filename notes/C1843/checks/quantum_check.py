# AME(4,3) is 2-uniform: check QFI metric splits; third cumulant needs 3-uniformity.
import numpy as np, itertools
rng=np.random.default_rng(3)
def herm(q):
    A=rng.normal(size=(q,q))+1j*rng.normal(size=(q,q));H=(A+A.conj().T)/2;return H-np.trace(H)/q*np.eye(q)
def H_on(psi,Hs):
    out=np.zeros_like(psi)
    for i,H in enumerate(Hs): out=out+np.moveaxis(np.tensordot(H,psi,(1,i)),0,i)
    return out
def test(psi,n,q,name):
    Hs=[herm(q) for _ in range(n)];a=H_on(psi,Hs);b=H_on(a,Hs)
    v=np.vdot
    print(name,'mean',round(abs(v(psi,a)),12),'second',v(a,a).real,sum(np.trace(H@H).real for H in Hs)/q,'third',v(a,b).real,sum(np.trace(H@H@H).real for H in Hs)/q)
q=3;p=np.zeros((q,)*4,complex)
for a,b in itertools.product(range(q),repeat=2): p[a,b,(a+b)%q,(a+2*b)%q]=1/q
test(p,4,3,'AME(4,3), 2-uniform:')
# [6,3,4] over F_5 RS code state: 3-uniform AME(6,5)
q=5;p=np.zeros((q,)*6,complex)
for c in itertools.product(range(q),repeat=3):
    w=[(c[0]+c[1]*x+c[2]*x*x)%q for x in range(5)]+[c[2]];p[tuple(w)]=q**-1.5
test(p,6,5,'AME(6,5), 3-uniform:')
