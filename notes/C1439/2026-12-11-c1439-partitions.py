"""Exact C1439 block restrictions. Bit i represents coordinate i, starting at zero."""
from itertools import combinations, product
from pathlib import Path
import argparse
import hashlib
import json
from functools import reduce
from operator import xor

pairs = list(combinations(range(10), 2))
rays = [1 << i for i in range(5)]
rays += [rays[(i-1)%5] ^ rays[i] ^ rays[(i+1)%5] for i in range(5)]
def bits(m):
    return [i for i in range(m.bit_length()) if m >> i & 1]
def dot(x,y):
    return (x & y).bit_count() % 2
def vector(m):
    return reduce(xor,(rays[i] for i in bits(m)),0)
deps = [m for m in range(1,1024) if not vector(m)]
circuits = [m for m in deps if not any(x != m and x & m == x for x in deps)]
normals = [(n,sum(1 << i for i,y in enumerate(rays) if dot(n,y))) for n in range(1,32)]
def equations(blocks):
    for m in circuits:
        for j in range(10):
            total = sum(B for B in blocks if B & (m | (1<<j)))
            for n,bad in normals:
                if bad & total:
                    continue
                row = 0
                for i in bits(m):
                    if i==j:
                        if i>=5:
                            row ^= dot(n,1<<(i-5))
                    else:
                        row ^= n << (1+5*pairs.index(tuple(sorted((i,j)))))
                        if i>j:
                            row ^= dot(n,rays[i]&rays[j])
                yield row
def contradiction(blocks):
    pivots = {}
    for r,x in enumerate(equations(blocks)):
        used=1<<r
        while x>1:
            k=x.bit_length()-1
            if k not in pivots:
                pivots[k]=x,used
                break
            y,history=pivots[k]
            x ^= y
            used ^= history
        if x==1:
            rows=[(m,j,n) for m in circuits for j in range(10) for n,bad in normals
                  if all(not B&bad for B in blocks if B&(m|1<<j))]
            return [rows[i] for i in bits(used)]
    raise AssertionError("missing contradiction")

Y = [[int(i==j) for j in range(5)] for i in range(5)]
Y += [[int((j-i)%5 in [1,4])-int(i==j) for j in range(5)] for i in range(5)]
def inner(a,b):
    return sum(x*y for x,y in zip(a,b))
def signed(m):
    for rest in product([1,-1],repeat=m.bit_count()-1):
        c=list(zip(bits(m),(1,)+rest))
        if all(sum(s*Y[i][k] for i,s in c)==0 for k in range(5)):
            return c
    raise ValueError(m)
rels = [(m,signed(m)) for m in circuits]
def support(n):
    return sum(1<<i for i,y in enumerate(Y) if inner(n,y))
dual = [(n,bad) for n,bad in normals if not any(h!=bad and h&bad==h for _,h in normals)]
def lift(n,bad):
    return next(t for t in product([-1,0,1],repeat=5) if support(t)==bad and sum((x%2)<<i for i,x in enumerate(t))==n)
cocircuits = [(lift(n,bad),bad) for n,bad in dual]
def ieqs(blocks):
    for m,c in rels:
        for j in range(10):
            total=sum(B for B in blocks if B&(m|1<<j))
            for n,bad in cocircuits:
                if bad&total:
                    continue
                row={}
                z=0
                for i,s in c:
                    if i==j:
                        z+=s*sum(x*((y*y-y)//2) for x,y in zip(n,Y[i]))
                    else:
                        idx=5*pairs.index(tuple(sorted((i,j))))
                        if i>j:
                            z+=s*sum(x*y*t for x,y,t in zip(n,Y[i],Y[j]))
                        for k,x in enumerate(n):
                            if x:
                                row[idx+k]=s*x*(1 if i<j else -1)
                yield row,-z
def isolve(blocks):
    pivots={}
    for row,z in ieqs(blocks):
        while row:
            k=max(row)
            if k not in pivots:
                a=row.pop(k)
                if abs(a)!=1:
                    return 'nonunit',a
                pivots[k]=({i:a*x for i,x in row.items()},z*a)
                break
            f=row.pop(k)
            t,b=pivots[k]
            z-=f*b
            for i,x in t.items():
                u=row.get(i,0)-f*x
                if u:
                    row[i]=u
                else:
                    row.pop(i,None)
        else:
            if z:
                return 'fail',z
    w=[0]*225
    for k in sorted(pivots):
        row,z=pivots[k]
        w[k]=z-sum(x*w[i] for i,x in row.items())
    return 'ok',w
def partitions():
    for t in combinations(range(10),3):
        m=sum(1<<i for i in t)
        yield [m]+[1<<i for i in bits(1023^m)]
    for (i,j),(k,l) in combinations(pairs,2):
        m,n=(1<<i)+(1<<j),(1<<k)+(1<<l)
        if not m&n:
            yield [m,n]+[1<<i for i in bits(1023^(m+n))]


def check_dual(blocks,witness):
    # Reconstruct the integral identities, counting coefficients before reduction.
    counts={(i,j):[0]*5 for i,j in pairs}
    constant=0
    for m,j,n in witness:
        c=signed(m)
        functional=[(n>>k)&1 for k in range(5)]
        for block in blocks:
            if (m|1<<j)&block:
                for i in bits(block):
                    assert inner(Y[i],functional)%2==0
        for i,s in c:
            for k,x in enumerate(functional):
                a,b=Y[i][k],Y[j][k]
                if i==j:
                    constant+=s*x*((a*a-a)//2)
                elif i<j:
                    counts[i,j][k]+=s*x
                else:
                    counts[j,i][k]-=s*x
                    constant+=s*x*a*b
    assert constant%2 and all(v%2==0 for row in counts.values() for v in row)

def verify_primal(blocks,w):
    # Check actual integer vectors, without eliminating unknowns or testing ranks mod 2.
    T={}
    for i in range(10):
        T[i,i]=tuple((x*x-x)//2 for x in Y[i])
    for r,(i,j) in enumerate(pairs):
        T[i,j]=w[5*r:5*r+5]
        T[j,i]=[a*b-x for a,b,x in zip(Y[i],Y[j],T[i,j])]
    # Every hyperplane of the vector configuration has a {-1,0,1} normal
    # by total unimodularity. Test all such normals up to sign.
    hats=[(sum(1<<i for i in range(10) if inner(Y[i],n)==0),n)
          for n in product((-1,0,1),repeat=5) if n>(0,)*5]
    for m,c in rels:
        for j in range(10):
            joined=0
            for B in blocks:
                if B&m or j in bits(B):
                    joined |= B
            if joined.bit_count()>6:  # every cocircuit has size at least four
                continue
            normals_here=[n for zero,n in hats if zero&joined==joined]
            if normals_here:
                v=[sum(s*T[i,j][k] for i,s in c) for k in range(5)]
                assert all(inner(v,n)==0 for n in normals_here)

def rotate(m):
    return ((m&15)<<1)|((m&16)>>4)|((m&480)<<1)|((m&512)>>4)

def digest(obj):
    return hashlib.sha256(json.dumps(obj,separators=(',',':')).encode()).hexdigest()

def generate():
    assert __debug__
    assert len(circuits)==30 and len(cocircuits)==30
    assert min(b.bit_count() for _,b in normals)==4
    assert all(vector(m)==0 and all(sum(u*Y[i][k] for i,u in c)==0
               for k in range(5)) for m,c in rels)
    blocks=[96,1,2,4,8,16,128,256,512]
    proof=contradiction(blocks)
    check_dual(blocks,proof)
    masks=[[reduce(xor,(n for m,j,n in proof if j==k and m>>i&1),0)
            for k in range(10)] for i in range(10)]
    assert all(masks[i][j]==masks[j][i] for i,j in pairs)
    assert (sum(dot(masks[i][i],1<<(i-5)) for i in range(5,10))+
            sum(dot(masks[i][j],rays[i]&rays[j]) for i,j in pairs))%2==1
    hashes=[]
    for p in partitions():
        q=p
        reason,w=isolve(q)
        if reason=='nonunit':
            q=list(map(rotate,p))
            reason,w=isolve(q)
        assert reason=='ok'
        verify_primal(q,w)
        hashes.append(digest([p,q,w]))
    assert len(hashes)==len(set(hashes))==750
    return dict(schema=2,rays=Y,masks=masks,nine_blocks=blocks,dual_rows=proof,
                eight_count=len(hashes),eight_witness_digest=digest(hashes))

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("assertions required")
    parser=argparse.ArgumentParser()
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check',action='store_true')
    mode.add_argument('--write',action='store_true')
    args=parser.parse_args()
    data=(json.dumps(generate(),sort_keys=True,separators=(',',':'))+'\n').encode()
    target=Path(__file__).with_suffix('.json')
    if args.write:
        target.write_bytes(data)
    assert target.read_bytes()==data
    print('Verified nine-block contradiction and 750 integral eight-block extensions.')
