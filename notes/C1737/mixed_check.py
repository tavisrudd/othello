"""Independent derivative cross-check at the first and reserved CRT primes."""
from mixed import primes, residues, vector
from flint import nmod_poly

def interpolate(q):
    # A different cyclotomic root permutes the elliptic torsion points.
    base = 2
    while (r:=pow(base,(q-1)//29,q)) == 1:
        base += 1
    t = nmod_poly([0,1],q)
    out=[]
    for s,h in residues(q,pow(r,3,q)):
        # Interpolate N as a polynomial of degree at most 420 in c^2.
        p = t*0
        basis = t**0
        for k in range(421):
            value = int(h.resultant(1-k*s))
            p += (value-int(p(k)))*pow(int(basis(k)),-1,q)%q*basis
            basis *= t-k
        dp = p.derivative()
        for c in range(1,29):
            out.extend((int(p(c*c)),2*c*int(dp(c*c))%q))
    return out

if __name__=='__main__':
    qs = list(primes())
    for q in [qs[0],qs[-1]]:
        if interpolate(q) != vector(q):
            raise SystemExit('interpolation mismatch')
        print(q, '84 norms and derivatives passed')
