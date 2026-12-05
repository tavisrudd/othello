"""A smoothness test in the six-letter lattice at the dyadic trait."""
from itertools import product
import subprocess,sys
from check import macaulay, monomials
from collections import Counter

letters = (5,0,1,4,2,3)
def action(a,b,c,d,q):
    n,z = (a,c) if q==5 else (a*q+b,c*q+d)
    return 5 if z%5==0 else n*pow(z,-1,5)%5
triples = {tuple(sorted(letters.index(action(a,b,c,d,i)) for i in (5,0,1)))
           for a,b,c,d in product(range(5), repeat=4) if (a*d-b*c)%5==1}
assert len(triples)==10
basis = [tuple(int(i==k) for k in range(5)) for i in range(5)]
six = [[(v,1)] for v in basis] + [[(v,-1) for v in basis]]
def polynomial(terms):
    coeffs=Counter()
    for i,j,k in terms:
        for (a,x),(b,y),(c,z) in product(six[i],six[j],six[k]):
            coeffs[tuple(sum(e) for e in zip(a,b,c))]+=x*y*z
    return coeffs
p3=polynomial((i,i,i) for i in range(6))
g3=polynomial(triples)
import check
check.terms = [(e, g3[e], p3[e]) for e in set(g3)|set(p3)]
if __name__=='__main__':
    for name,n,d in [('A',(0,-1),(1,0)),('B',(-3,6),(14,-1))]:
        rows=macaulay(n,d)
        field=' '.join(str(row[j]%2) for j in range(420) for row in rows)
        reduced=subprocess.run([sys.argv[1],'2'],input=field,text=True,capture_output=True,check=True)
        print(name,'dyadic rank in the six-letter lattice',len(reduced.stdout.split()))
