"""Cross-check the third edge with interpolation in the extra coefficient."""
from extra_edge import *

def test(q):
    base=2
    while (r:=pow(base,(q-1)//29,q))==1:
        base+=1
    h,d,e=residues(q,pow(r,5,q))
    from flint import nmod_poly
    t=nmod_poly([0,1],q)
    p,b=t*0,t**0
    d7=d.pow_mod(7,h)
    a=3*d.pow_mod(3,h)
    e2=e.pow_mod(2,h)
    for i in range(841):
        v=int(h.resultant((e*(a+i*e2)**2-d7)%h))
        p+=(v-int(p(i)))*pow(int(b(i)),-1,q)%q*b
        b*=t-i
    if [int(p(13)),int(p.derivative()(13))]!=spec(q):
        raise SystemExit('extra-edge interpolation mismatch')

if __name__=='__main__':
    qs=list(islice(primes(),BITS//60+3))
    for q in (qs[0],qs[-1]):
        test(q)
        print(q,'extra-edge interpolation passed')
