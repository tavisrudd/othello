"""Direct specialization at two primes and independent pairwise support checks."""
from paths import *

def verify():
    vals = list(islice(primes(),BITS//60+3))
    for q in (vals[0],vals[-1]):
        p = nmod_poly(form(q),q)
        r=next(pow(i,(q-1)//29,q) for i in range(2,q) if pow(i,(q-1)//29,q)!=1)
        h,d,e=residues(q,pow(r,5,q))
        for a,b in [(1,3),(2,6),(5,-11),(24,7),(64,-3)]:
            v,u=eval_form([fmpz(int(p[k])) for k in range(421)],a,b)
            a0=b*b*e-a*a*d
            assert v%q==int(h.resultant(a0))
            g,z,_=a0.xgcd(h)
            assert g==1
            assert u%q==int(v*int((2*b*e*z*h.derivative()%h)[419])%q)
    w=shared([fmpz(x) for x in [35,9,21,55,19,49,13]])
    assert w==[35,3,21,5,1,49,1]
    print("direct norms, derivative traces and shared gcd checks passed")

if __name__=='__main__':
    verify()
