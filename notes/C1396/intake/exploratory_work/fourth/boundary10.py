from functools import lru_cache
from collections import Counter
from itertools import product
from explore import paley9

C=paley9().tolist(); N=len(C); ALL=(1<<N)-1; P=101

def inds(mask): return [i for i in range(N) if mask>>i&1]
@lru_cache(None)
def subs(mask): return tuple(sum(1<<i for i,b in zip(inds(mask),v) if b) for v in product((0,1),repeat=mask.bit_count()))

def rank_raw(s,t):
    if not s or not t:return 0
    A=[[C[i][j]%P for j in inds(t)] for i in inds(s)]; k=0
    for j in range(len(A[0])):
        v=next((v for v in range(k,len(A)) if A[v][j]),None)
        if v is None:continue
        A[k],A[v]=A[v],A[k]; inv=pow(A[k][j],-1,P)
        A[k]=[(a*inv)%P for a in A[k]]
        for v in range(k+1,len(A)):
            h=A[v][j]
            if h: A[v]=[(a-h*b)%P for a,b in zip(A[v],A[k])]
        k+=1
        if k==len(A):break
    return k
@lru_cache(None)
def rank_sorted(s,t):return rank_raw(s,t)
def rank(s,t):return rank_sorted(*sorted((s,t)))

def full(s,t,r):
    return all(rank(s^(1<<i),t)==r for i in inds(s)) and all(rank(s,t^(1<<j))==r for j in inds(t))

if __name__=='__main__':
    strata={}
    for s in range(1,ALL):
        for t in subs(ALL^s):
            if not t:continue
            r=rank(s,t); p=s.bit_count();q=t.bit_count()
            if r<min(p,q) and full(s,t,r):strata[s,t]=r
    counts=Counter((s.bit_count(),t.bit_count(),r) for (s,t),r in strata.items()); print('strata',len(strata));print('p q r count dim')
    for (p,q,r),c in sorted(counts.items()):print(p,q,r,c,p+q-2*r-2)
    maximal={}
    for (s,t),r in strata.items():
        U=ALL^s^t; covered=False
        for a in subs(U):
            if covered:break
            if rank(s|a,t)!=r:continue
            for b in subs(U^a):
                if not (a or b) or (s|a,t|b) not in strata:continue
                if rank(s,t|b)==r:
                    covered=True;break
        if not covered:maximal[s,t]=r
    print('components',len(maximal));print('p q r count dim')
    for (p,q,r),c in sorted(Counter((s.bit_count(),t.bit_count(),r) for (s,t),r in maximal.items()).items()):print(p,q,r,c,p+q-2*r-2)
    print('full cuts',sum((s|t)==ALL for s,t in strata)); print('full cuts maximal',sum((s|t)==ALL for s,t in maximal))
    from math import comb
    def poly(s,t):
        count=Counter()
        for a in subs(s):count[a.bit_count()-rank(a,t)]+=(-1)**((s^a).bit_count())
        d=max(count); out=[];carry=0
        for i in range(d,0,-1):
            carry+=count[i];out.append(carry)
        assert carry+count[0]==0
        return tuple(out[::-1])
    profiles=Counter((s.bit_count(),t.bit_count(),poly(s,t),poly(t,s)) for s,t in strata)
    print('stratum polynomial profiles (coeffs ascending):')
    total=Counter()
    for (p,q,f,g),c in sorted(profiles.items()):
        print(p,q,f,g,c)
        for i,a in enumerate(f):
            for j,b in enumerate(g):total[i+j]+=c*a*b
    print('boundary point count polynomial', sorted(total.items()), 'Euler characteristic',sum(total.values()))
    plus=[(1,)+v for v in product((-1,1),repeat=9) if all(sum(C[i][j]*x for j,x in enumerate((1,)+v))==3*y for i,y in enumerate((1,)+v))]
    minus=[(1,)+v for v in product((-1,1),repeat=9) if all(sum(C[i][j]*x for j,x in enumerate((1,)+v))==-3*y for i,y in enumerate((1,)+v))]
    from itertools import combinations
    def cuts(V):
        S={sum(1<<i for i,(a,b) in enumerate(zip(s,t)) if a==b) for s,t in combinations(V,2)}
        return S|{ALL^s for s in S}
    pc,mc=cuts(plus),cuts(minus)
    assert len(pc)==len(mc)==30 and not pc&mc
    assert {(s,t) for s,t in strata if (s|t)==ALL}=={(s,ALL^s) for s in pc|mc}
    print('full cuts = 30 plus + 30 minus circle endpoints (supports only)')
