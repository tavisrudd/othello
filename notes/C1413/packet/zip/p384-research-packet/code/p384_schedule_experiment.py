from collections import Counter
from random import Random
from statistics import mean
from cryptography.hazmat.primitives.asymmetric import ec

P = 2**384 - 2**128 - 2**96 + 2**32 - 1
N = int('FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFC7634D81F4372DDF581A0DB248B0A77AECEC196ACCC52973', 16)
B = 64
D = tuple(range(-63, 64, 2))
G = (int('AA87CA22BE8B05378EB1C71EF320AD746E1D3B628BA79B9859F741E082542A385502F25DBF55296C3A545E3872760AB7',16), int('3617DE4A96262C6F5D9E98BF9292DC29F8F41DBD289A147CE9DA3113B5F0B8C00A60B1CE1D7E819D7A431D7C90EA0E5F',16))

def digits(k):
    assert 0 < k < B**64 and k & 1
    a = (k - 1)//2 + 2**383
    return tuple(2*((a >> (6*i)) & 63)-63 for i in range(64))

def representation_count(k):
    states = Counter({(k, 0): 1})
    for _ in range(64):
        nxt = Counter()
        for (r, weight), count in states.items():
            for d in (0, *D):
                if (r-d) % B == 0:
                    nxt[((r-d)//B, weight+bool(d))] += count
        states = nxt
    return {weight: count for (r, weight), count in states.items() if r == 0}

def affine_add(a, b):
    if a is None: return b
    if b is None: return a
    x, y = a
    u, v = b
    if x == u:
        if (y+v) % P == 0: return None
        lam = (3*x*x-3)*pow(2*y, -1, P) % P
    else:
        lam = (v-y)*pow(u-x, -1, P) % P
    X = (lam*lam-x-u) % P
    return X, (lam*(x-X)-y) % P

def table():
    out = []
    base = G
    for _ in range(64):
        twice = affine_add(base, base)
        row = [base]
        for _ in range(31): row.append(affine_add(row[-1], twice))
        out.append(row)
        for _ in range(6): base = affine_add(base, base)
    return out

def select(table, i, digit):
    x,y = table[i][(abs(digit)-1)//2]
    return x, y if digit > 0 else (-y)%P, 1

def components(a, b):
    x1,y1,z1 = a
    x2,y2,z2 = b
    a2,b2 = z1*z1%P, z2*z2%P
    u1,u2 = x1*b2%P,x2*a2%P
    s1,s2 = y1*z2*b2%P,y2*z1*a2%P
    h,r = (u2-u1)%P,(s2-s1)%P
    assert z1 and z2 and h
    return a2,b2,u1,u2,s1,h,r

def incomplete_add(a,b):
    _,_,u1,u2,s1,h,r = components(a,b)
    hh=h*h%P
    hhh=h*hh%P
    v=u1*hh%P
    x=(r*r-hhh-2*v)%P
    y=(r*(v-x)-s1*hhh)%P
    z=h*a[2]*b[2]%P
    return x,y,z

def x_only_add(a,b):
    a2,b2,u1,u2,_,h,r = components(a,b)
    hh=h*h%P
    num=(r*r-hh*(u1+u2))%P
    den=hh*a2*b2%P
    return num*pow(den,-1,P)%P

def balanced(items):
    if len(items)==1: return items[0]
    half=len(items)//2
    return incomplete_add(balanced(items[:half]), balanced(items[half:]))

def batch_inverse(xs):
    prefixes = [xs[0]]
    for x in xs[1:]: prefixes.append(prefixes[-1]*x % P)
    z = pow(prefixes[-1], -1, P)
    out = [0]*len(xs)
    for i in range(len(xs)-1, 0, -1):
        out[i] = z*prefixes[i-1] % P
        z = z*xs[i] % P
    out[0] = z
    return out

def affine_layer(pairs, x_only=False):
    den = [(b[0]-a[0])%P for a,b in pairs]
    assert all(den)
    out=[]
    for ((x,y),(u,v)),inv in zip(pairs,batch_inverse(den)):
        slope=(v-y)*inv%P
        X=(slope*slope-x-u)%P
        out.append(X if x_only else (X,(slope*(x-X)-y)%P))
    return out

def batch_tree(tab, nonces):
    groups=[]
    for k in nonces:
        ds=digits(k if k&1 else N-k)
        groups.extend([[select(tab,i,ds[i])[:2] for i in range(30)],
                       [select(tab,i,ds[i])[:2] for i in range(30,64)]])
    layers=[]
    while any(len(g)>1 for g in groups):
        pairs=[(a,b) for g in groups for a,b in zip(g[::2],g[1::2])]
        results=iter(affine_layer(pairs))
        layers.append(len(pairs))
        groups=[[next(results) for _ in range(len(g)//2)]+(g[-1:] if len(g)%2 else []) for g in groups]
    root=[(a[0],b[0]) for a,b in zip(groups[::2],groups[1::2])]
    layers.append(len(root))
    return affine_layer(root,x_only=True),layers

def scalar_test(ds, left, right, rng):
    def walk(items):
        while len(items)>1:
            rng.shuffle(items)
            nxt=[]
            for a,b in zip(items[::2],items[1::2]):
                assert a%N and b%N and (a-b)%N and (a+b)%N
                nxt.append(a+b)
            if len(items)%2: nxt.append(items[-1])
            items=nxt
        return items[0]
    a=walk([ds[i]*B**i for i in left])
    b=walk([ds[i]*B**i for i in right])
    assert a%N and b%N and (a-b)%N and (a+b)%N

def divstep_count(f,g,step):
    delta=1
    count=0
    while g:
        if delta>0 and g&1:
            delta,f,g=step-delta,g,(g-f)//2
        else:
            delta,g=delta+step,(g+(g&1)*f)//2
        count+=1
    assert abs(f)==1
    return count

def inversion_experiment():
    rng=Random(384)
    print('Published standard divstep hull bound:',max(2*((2455*384+1402)//1736),2*((2455*384+1676)//1736)-1))
    print('Published generic half-delta bound:',(45907*384+26313)//19929)
    for modulus in (P,N):
        vals=[1,2,modulus-1,modulus-2,*[2**i for i in range(1,384)],*[rng.randrange(1,modulus) for _ in range(2000)]]
        for step in (1,2):
            counts=[divstep_count(modulus,x,step) for x in vals]
            print('Modulus', 'p' if modulus==P else 'n', 'divstep variant',step,'samples',len(vals),'mean',round(mean(counts),2),'max',max(counts))

def main():
    rng=Random(384)
    ds=digits(N)
    assert sum(d*B**i for i,d in enumerate(ds))==N
    assert representation_count(N)=={64:1}
    negative=[i for i,d in enumerate(ds) if d<0]
    print('Representations of N by Hamming weight:',representation_count(N))
    print('Safe unordered root partitions:',sum(2**i for i in negative))
    print('Largest negative digit index:',max(negative))
    collision=2*ds[-1]*B**63-N
    assert 0<collision<N and collision%2
    cd=digits(collision)
    a=sum(cd[i]*B**i for i in range(63)); b=cd[63]*B**63
    assert (a-b)%N==0
    print('Natural-order counterexample:',hex(collision))
    left=tuple(range(30)); right=tuple(range(30,64))
    boundary={1,2,N-1,N-2,N//2,N//2+1,collision,N-collision}
    for i in range(1,64):
        for k in (B**i-1,B**i,B**i+1,N-B**i-1,N-B**i,N-B**i+1):
            if 0<k<N: boundary.add(k)
    values=list(sorted(boundary))+[rng.randrange(1,N) for _ in range(10000)]
    for k in values:
        k1=k if k&1 else N-k
        ds=digits(k1)
        assert sum(d*B**i for i,d in enumerate(ds))==k1
        scalar_test(ds,left,right,rng)
    print('Scalar recoding and randomized-tree tests:',len(values))
    tab=table()
    values=list(sorted(boundary))+[rng.randrange(1,N) for _ in range(512)]
    for k in values:
        ds=digits(k if k&1 else N-k)
        a=balanced([select(tab,i,ds[i]) for i in left]); b=balanced([select(tab,i,ds[i]) for i in right])
        x=x_only_add(a,b)
        ref=ec.derive_private_key(k,ec.SECP384R1()).public_key().public_numbers().x
        assert x==ref
    print('Elliptic-curve x-coordinate comparisons with cryptography:',len(values))
    for batch_size in (1, 2, 4, 8, 16, 32):
        nonces=[rng.randrange(1,N) for _ in range(batch_size)]
        xs,layers=batch_tree(tab,nonces)
        assert layers==[batch_size*i for i in (32,15,8,4,2,1,1)]
        refs=[ec.derive_private_key(k,ec.SECP384R1()).public_key().public_numbers().x for k in nonces]
        assert xs==refs
        print('Batch affine tree:',batch_size,'signatures;',len(layers),'field inversions;',sum(layers),'additions; passed')
    for m in (63,64):
        q,r=divmod(2080,m)
        cap=(2*q)**(m-r)*(2*(q+1))**r
        print('Table-budget bound:',m,'windows;',cap.bit_length(),'bits; enough?',cap>=N-1)
    inversion_experiment()
    print('All checks passed')

if __name__=='__main__': main()
