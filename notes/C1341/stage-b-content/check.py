"""Find integral maximal minors of the two specialized Macaulay matrices."""
from itertools import product
from math import gcd
from random import Random
from subprocess import run
import sys
from flint import fmpz_mat

def monomials(d, n):
    if n == 1:
        yield (d,)
    else:
        for a in range(d + 1):
            for tail in monomials(d-a, n-1):
                yield (a,) + tail

# b=(1+sqrt(-11))/2, b^2=b-3. Each term has coefficient A*t+B.
terms = [
    ((3,0,0,0,0),1,0), ((2,1,0,0,0),1,-3), ((1,2,0,0,0),-2,-3),
    ((0,3,0,0,0),-1,0), ((1,0,2,0,0),0,3), ((0,1,2,0,0),-1,0),
    ((1,0,0,2,0),1,0), ((0,1,0,2,0),1,3), ((0,0,1,1,1),2,0),
    ((1,0,0,0,2),-1,-3), ((0,1,0,0,2),0,-3)
]

def macaulay(n, d):
    columns = {x:i for i,x in enumerate(monomials(6,5))}
    result = []
    for a, h in product(range(5), monomials(4,5)):
        row = [0]*420
        for exp, slope, const in terms:
            if not exp[a]:
                continue
            dest = [x+y for x,y in zip(exp,h)]
            dest[a] -= 1
            j = 2*columns[tuple(dest)]
            row[j] += exp[a]*(slope*n[0]+const*d[0])
            row[j+1] += exp[a]*(slope*n[1]+const*d[1])
        brow = [k for x,y in zip(row[::2],row[1::2]) for k in (-3*y, x+y)]
        result += [row,brow]
    return result

def minor(rows, seed, binary):
    random = Random(seed)
    indices = list(range(len(rows)))
    random.shuffle(indices)
    data = ' '.join(str(rows[i][j]%23) for j in range(420) for i in indices)
    result = run([binary],input=data+'\n',text=True,capture_output=True,check=True)
    flat = list(map(int,result.stdout.split()))
    assert len(flat) == 420 and len(set(flat)) == 420
    pivots = [indices[i] for i in flat]
    return abs(int(fmpz_mat([rows[i] for i in pivots]).det()))

if __name__ == '__main__':
    for name,n,d in [('A',(0,-1),(1,0)),('B',(-3,6),(14,-1))]:
        rows = macaulay(n,d)
        common = 0
        for seed in (1341, 1342, 1343, 1344, 1345, 1346):
            v = minor(rows,seed,sys.argv[1])
            common = gcd(common,v)
            print(name, seed, 'minor decimal length', len(str(v)), flush=True)
        rest = common
        for p in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61):
            e=0
            while rest%p==0:
                rest//=p
                e+=1
            if e: print(name,'factor',p,e)
        print(name, 'remaining cofactor', rest)
        assert rest == 1
        for p in (5,7,13,19):
            field = ' '.join(str(row[j]%p) for j in range(420) for row in rows)
            reduced = run([sys.argv[1],str(p)],input=field,text=True,capture_output=True,check=True)
            print(name, 'rank at',p,len(reduced.stdout.split()))
