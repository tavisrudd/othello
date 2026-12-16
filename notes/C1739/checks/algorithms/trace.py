import numpy as np, itertools, random
from math import comb
rng=np.random.default_rng(3)
def sgn(n): 
    S=rng.choice([-1,1],(n,n)); S=np.triu(S,1); return S+S.T
def T(S,Y): A=S[np.ix_(Y,Y)]; B=A@A; return int((B*B).sum())
for d in (4,5,7,9):
    n=2*d; okf=okb=True
    for _ in range(30):
        S=sgn(n); Y=sorted(rng.choice(n,d,replace=False)); c=0
        for q in itertools.combinations(Y,4):
            tr={S[a,b]*S[b,e]*S[a,e] for a,b,e in itertools.combinations(q,3)}; c+=len(tr)==1
        okf&=T(S,Y)==d*(d-1)*(2*d-3)-8*comb(d,4)+32*c
        okb&=(c+comb(d,4))%2==sum(S[i,j]<0 for i,j in itertools.combinations(Y,2))%2
    print('d',d,'trace formula',okf,'parity bit',okb)
def rank2(rows):
    b={}
    for r in rows:
        while r:
            h=r.bit_length()
            if h in b: r^=b[h]
            else: b[h]=r;break
    return len(b)
def mask(Y,E): return sum(1<<E[p] for p in itertools.combinations(sorted(Y),2))
for d in (5,9,13):
    n=2*d;E={p:i for i,p in enumerate(itertools.combinations(range(n),2))}; D=comb(n,2)-n
    A=list(range(d)); Q=[set(A)]
    sw=lambda I,K: (set(A)-set(I))|{d+k for k in K}
    Q+=[sw([i],[k]) for i in range(d-1) for k in range(d)]
    Q+=[sw([0,1],[k,l]) for k,l in itertools.combinations(range(d),2)]
    Q+=[sw([i,j],[0,1]) for i,j in itertools.combinations(range(d-1),2) if (i,j) not in((0,1),(0,2))]
    print('d',d,'queries',len(Q),'distinct',len({frozenset(q) for q in Q}),'D',D,'rank',rank2([mask(q,E) for q in Q]))
    # seven matchings
    a=lambda i:i; b=lambda i:d+i
    def pm(par): return [(i,i+1) for i in range(par,d-1,2)],(d-1 if par==0 else 0)
    Ms=[]
    for p in (0,1):
        for q in (0,1):
            x,fx=pm(p);y,fy=pm(q); Ms.append(x+[(d+u,d+v) for u,v in y]+[(fx,d+fy)])
    for pi in (list(range(d)),[(i+1)%d for i in range(d)],[1,0]+list(range(2,d))): Ms.append([(i,d+pi[i]) for i in range(d)])
    rows=[]
    for M in Ms:
        for (u,v),(x,y) in itertools.combinations(M,2):
            rows.append(sum(1<<E[tuple(sorted(t))] for t in ((u,x),(u,y),(v,x),(v,y))))
    for k in range(1,8): pass
    print('   seven matchings rank',rank2(rows),'six',max(rank2([r for i,r in enumerate(rows) if i//comb(d,2)!=j]) for j in range(7)))
# d=5 all halves: min weight search by random low-weight + exhaustive up to 4 edges
n=10;Ed=list(itertools.combinations(range(n),2)); H=list(itertools.combinations(range(n),5))
col=[sum(1<<h for h,Y in enumerate(H) if set(e)<=set(Y)) for e in Ed]
best=999
for k in range(1,5):
    for s in itertools.combinations(range(45),k):
        x=0
        for i in s: x^=col[i]
        if x: best=min(best,x.bit_count())
print('min weight of full table, <=4 edges',best,'needed >=19')
