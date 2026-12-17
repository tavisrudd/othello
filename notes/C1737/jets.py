"""Binary conditions for integral half-traces. Run from notes/C1737."""
from even import P, psi, correction
from pathlib import Path
import json, sys

H=psi(29)
def scaled(j,l):
    e=4*j//3-4*l//3
    h=int(H[420-j+l])
    assert h%(1<<e)==0
    return (h>>e)&1

t=P([0,1],2)
one=t**0
zero=P([],2)
F=P([scaled(420,3*i) for i in range(141)],2)
fac=sorted([p for p,m in F.factor()[1]],key=str)
assert len(fac)==5 and all(p.degree()==28 for p in fac)
def crt(p):
    h=F//p
    return h*(h.pow_mod(2**28-2,p))%F
ids=[crt(p) for p in fac]
assert sum(ids,zero)==one and all(v*v%F==v for v in ids)
def pack(v):
    return sum(int(c)<<i for i,c in enumerate(v))

def at(k):
    return t.pow_mod(4**k,F),t.pow_mod((-2*((4**k-1)//3))%(2**28-1),F)
tf,af=at(5)
tb,ab=at(9)
assert tb.compose_mod(tf,F)==t and af*ab.compose_mod(tf,F)%F==one

def symbol(j):
    k,r=divmod(j,3)
    v=t**(k+r)%F
    if r==0:
        return v,zero,(t*v%F if k%2 else zero)
    if r==1:
        return zero,v,zero
    return zero,zero,v

def row(z):
    u,v,w=z
    square=(af*v.compose_mod(tf,F))**2%F
    root=t*(ab*v.compose_mod(tb,F)%F).pow_mod(2**27,F)%F
    return pack(u),pack(w+square),pack(root)

def combine(indices,rows):
    a=b=c=0
    for i in indices:
        u,v,w=rows[i]
        a^=u
        b^=v
        c^=w
    return a,b,c

def basis():
    raw=[row(symbol(i)) for i in range(420)]
    Q=[combine((l for l in range(j+1) if scaled(j,l)),raw) for j in range(420)]
    out=Q[:]
    for i,r in zip(*correction()):
        out[420-i]=combine((420-l for l,c in enumerate(r,1) if c%2),Q)
    return out

def reduce_rows(rows):
    piv={}
    for x in rows:
        while x:
            i=x.bit_length()-1
            if i in piv:
                x^=piv[i]
            else:
                piv[i]=x
                break
    for i in sorted(piv):
        for j in piv:
            if i<j and (piv[j]>>i)&1:
                piv[j]^=piv[i]
    return [piv[j] for j in sorted(piv)]

def transpose(cols,n):
    return [sum(((c>>j)&1)<<i for i,c in enumerate(cols)) for j in range(n)]

def record():
    Q=basis()
    # Equation rows have c0 at the most significant bit.
    base=[u for u,v,w in Q]
    R=reduce_rows(transpose(base[::-1],140))
    assert len(R)==140
    # Eliminate on auxiliary bits first for the actual union.
    binary=reduce_rows(x for x in reduce_rows(transpose(base[::-1]+list(map(pack,ids)),140)) if x.bit_length()<=420)
    ranks=[]
    for mask in range(32):
        odd=sum((ids[i] for i in range(5) if mask>>i&1),zero)
        def prod(v):
            return pack(P([(v>>i)&1 for i in range(140)],2)*odd%F)
        cols=[u+((w^prod(v))<<140) for u,w,v in Q]
        rhs=pack(one+odd)
        equations=reduce_rows(transpose([rhs]+cols[::-1],280))
        assert 1 not in equations
        ranks.append([len(equations),sum(x.bit_length()<=143 for x in equations)])
    return dict(id_degrees=sorted(v.degree() for v in ids),
                ranks=ranks,tail=[hex(x) for x in binary if x.bit_length()<=142],
                rank=len(binary))

if __name__=='__main__':
    out=json.dumps(record(),sort_keys=True)+'\n'
    if sys.argv[1:]==['--check']:
        assert out==Path("jets.json").read_text()
    else:
        print(out,end='')
