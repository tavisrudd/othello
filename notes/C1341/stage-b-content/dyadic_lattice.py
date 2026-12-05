from itertools import product
from functools import reduce
from dyadic import p3, g3

def add(v,w): return (v[0]+w[0],v[1]+w[1])
def mul(v,w): return (v[0]*w[0]-3*v[1]*w[1],v[0]*w[1]+v[1]*w[0]+v[1]*w[1])
def val2(x):
    return (abs(x)&-abs(x)).bit_length()-1 if x else 1000
def valuation(z): return min(map(val2,z))
def residues(z): return (z[0]%2)+2*(z[1]%2)
def lift(v): return (v%2,v//2)
def fieldmul(x,y): return residues(mul(lift(x),lift(y)))
def gradient(poly,x):
    out=[0]*5
    for e,c in poly.items():
        for i,ei in enumerate(e):
            if ei%2:
                out[i]^=reduce(fieldmul,[residues(c)]+[y for j,y in enumerate(x) for _ in range(e[j]-(i==j))])
    return out
def change(poly,cols):
    out={}
    for e,c in poly.items():
        rows=[j for j in range(5) for _ in range(e[j])]
        for idx in product(range(5),repeat=3):
            a=tuple(idx.count(j) for j in range(5))
            v=reduce(mul,[cols[i][j] for i,j in zip(idx,rows)],c)
            out[a]=add(out.get(a,(0,0)),v)
    return out
def choose_basis(candidates):
    cols=[]
    span={(0,)*5}
    for v in candidates:
        if v in span: continue
        cols.append(v)
        span={tuple(a^fieldmul(c,b) for a,b in zip(w,v)) for w in span for c in range(4)}
    return cols
def marked(n,d):
    return {e:add(mul((g3[e],0),n),mul((p3[e],0),d)) for e in set(g3)|set(p3)}
def first(poly):
    sing=[v for v in product(range(4),repeat=5) if next((x for x in v if x),0)==1 and not any(gradient(poly,v))]
    base=choose_basis(sing)
    total=choose_basis(base+[tuple(int(i==j) for i in range(5)) for j in range(5)])
    degree=len(base)
    co=change(poly,[list(map(lift,v)) for v in total])
    print('plane',len(sing),degree,total)
    print('profile',[min(valuation(c) for e,c in co.items() if sum(e[:degree])==k) for k in range(4)])
    return co,degree,total

def neighbor(poly):
    co, k, basis = first(poly)
    central={}
    for e,c in co.items():
        den=2**sum(e[:k])
        assert all(2*a%den==0 for a in c)
        central[e]=tuple(2*a//den for a in c)
    coeff=lambda e: residues(central.get(e,(0,0)))
    xy=[[coeff(tuple(int(l==i)+2*int(l==j) for l in range(5))) for i in range(3)] for j in (3,4)]
    mixed=[coeff(tuple(int(l==i)+int(l>=3) for l in range(5))) for i in range(3)]
    dirs=[v for v in product(range(4),repeat=3) if next((x for x in v if x),0)==1 and all(reduce(int.__xor__,[fieldmul(x,y) for x,y in zip(a,v)])==0 for a in xy)]
    assert len(dirs)==1 and mixed==[0]*3
    w=dirs[0]
    # Change ternary variables to (x1,x2,x3), with x3 the common kernel.
    basis=choose_basis([tuple(w)+(0,0)]+[tuple(int(i==j) for i in range(5)) for j in range(5)])
    reordered=basis[1:3]+[basis[0]]+basis[3:]
    co=change(central,[list(map(lift,v)) for v in reordered])
    e3=(0,0,3,0,0)
    em=(1,1,1,0,0)
    print('binary-square rank 2, common kernel',w,'third cube and mixed coefficients',residues(co[e3]),residues(co[em]))
    assert residues(co[e3]) and residues(co[em])
    sing=[v for v in product(range(4),repeat=5) if next((x for x in v if x),0)==1 and not any(gradient(central,v))]
    print('special singular projective F4 points',len(sing),'span dimension',len(choose_basis(sing)))
    assert len(sing)==5 and len(choose_basis(sing))==5
if __name__=='__main__':
    for n,d in [((0,-1),(1,0)),((-3,6),(14,-1))]:
        neighbor(marked(n,d))
