#!/usr/bin/env python3
"""Independent finite group checks of the exact minimal field-degree formula."""
import csv,json
from itertools import combinations, permutations, product
from pathlib import Path

OUT=Path(__file__).resolve().parent/'results'


def minimum(n,r):
    assert 0<=r<=3**n
    if r==0:return 1
    if r==1:return 2*3**n
    s=0
    while 3**s<r:s+=1
    eps=int(r<=2*3**(s-1))
    B=max(0,2*s-n-1-eps)
    return (2**(r+1))*3**(n+s+B-1)


def group(n):
    N=3**n
    iv={a:pow(a,-1,N) for a in range(N) if a%3}
    for c in range(N):
        for d in iv:
            for b in range(3**(n-1)):
                yield tuple((c+d*x)*iv[(1+3*b*x)%N]%N for x in range(N))


def pointwise_minima(n):
    """Enumerate transformations and common fixed point sets of all triples including 0.
    The proof shows every pointwise stabilizer is determined by at most 3 points.
    No valuation formula is used in this enumerator.
    """
    N=3**n
    # A translation lets us take 0 in any nonempty subset. Only c=0 fixes it.
    stabilizer=[P for P in group(n) if P[0]==0]
    H=2*3**(3*n-2)
    assert len(stabilizer)==H//N and len(set(stabilizer))==len(stabilizer)
    masks=[]
    for x in range(N):
        bits=0
        for k,P in enumerate(stabilizer):
            if P[x]==x:bits|=1<<k
        masks.append(bits)
    triples=set(masks)|{masks[x]&masks[y] for x,y in combinations(range(1,N),2)}
    minima=[None]+[H]*(N)
    for mask in triples:
        size=mask.bit_count();assert size
        fixed=sum((mask&M)==mask for M in masks)
        idx=H//size;assert H%size==0
        for r in range(1,fixed+1):minima[r]=min(minima[r],idx)
    assert all((1<<r)*minima[r]==minimum(n,r) for r in range(1,N+1))
    # Exhaust every subset for N<=9 as a further independent check.
    if N<=9:
        full=[None]+[H]*N
        for r in range(1,N+1):
            for C in combinations(range(1,N),r-1):
                mask=masks[0]
                for x in C:mask&=masks[x]
                full[r]=min(full[r],H//mask.bit_count())
        assert full==minima
    print(f'PASS n={n}: exact group-derived minima for all {N} ranks, {len(triples)} pointwise stabilizers')
    return {'n':n,'group_order':H,'stabilizers_examined':len(triples),'permutation_indices':minima[1:]}


def signed_group_subgroups():
    """Exhaust all subgroups of the 48-element signed permutation group at n=1."""
    G=list(product(permutations(range(3)),product((-1,1),repeat=3)))
    lookup={g:i for i,g in enumerate(G)}
    identity=lookup[((0,1,2),(1,1,1))]
    def multiply(g,h):
        p,s=g;q,t=h
        return tuple(p[q[i]] for i in range(3)),tuple(t[i]*s[q[i]] for i in range(3))
    table=[[lookup[multiply(g,h)] for h in G] for g in G]
    traces=[sum(s[i] for i in range(3) if p[i]==i) for p,s in G]
    def closure(J,g):
        gens=list(J)+[g];res={identity};todo=[identity]
        while todo:
            a=todo.pop()
            for b in gens:
                c=table[a][b]
                if c not in res:res.add(c);todo.append(c)
        return frozenset(res)
    seen={frozenset({identity})};todo=list(seen)
    while todo:
        J=todo.pop()
        for g in range(48):
            if g not in J:
                K=closure(J,g)
                if K not in seen:seen.add(K);todo.append(K)
    mins=[48]*4;hist={}
    for J in seen:
        val=sum(traces[g] for g in J);assert val%len(J)==0
        rank=val//len(J);idx=48//len(J)
        hist[rank]=hist.get(rank,0)+1
        for r in range(rank+1):mins[r]=min(mins[r],idx)
    assert mins==[minimum(1,r) for r in range(4)]
    print('PASS all subgroups of signed group n=1:',len(seen),'minima',mins,'fixed dimension counts',hist)
    return {'subgroups':len(seen),'minimum_indices':mins,'invariant_dimension_histogram':hist}


def independent_capacity(n,r):
    """Enumerate all allowable (radius, constraint exponent) pairs using exact capacities."""
    if r<=1:return minimum(n,r)
    indices=[]
    for s in range(1,n+1):
        for B in range(n):
            capacity=3**s if B>=2*s-n-1 else 2*3**(n-s+1+B)
            if r<=capacity:indices.append(2**(r+1)*3**(n+s+B-1))
    return min(indices)


def main():
    OUT.mkdir(exist_ok=True)
    reports=[pointwise_minima(n) for n in (1,2,3,4)]
    subs=signed_group_subgroups()
    tests=0
    for n in range(1,11):
        for r in sorted({1,2,3,3**n,*[max(1,3**k+d) for k in range(n+1) for d in (-1,0,1)],*[max(1,2*3**k+d) for k in range(n) for d in (-1,0,1)]}):
            if r>3**n:continue
            assert independent_capacity(n,r)==minimum(n,r)
            tests+=1
    print('PASS capacity optimization at all transition sizes through n=10:',tests,'tests')
    with (OUT/'minima_through_n6.csv').open('w') as f:
        w=csv.writer(f);w.writerow(['n','r','minimum_extension_degree','permutation_index','rank_with_two_seed_classes'])
        for n in range(1,7):
            for r in range(1,3**n+1):w.writerow([n,r,minimum(n,r),minimum(n,r)//2**r,r+2])
    examples=[]
    for n in (3,6,20):
        for r in (1,2,3,10,27,100,729):
            if r>3**n:continue
            examples.append({'n':n,'r':r,'degree':str(minimum(n,r)),'permutation_index':minimum(n,r)//2**r})
    (OUT/'certificate.json').write_text(json.dumps({'finite_group_checks':reports,'subgroup_check':subs,'capacity_checks':tests,'examples':examples},indent=2)+'\n')
    print('PASS arithmetic formula and all recorded checks')

if __name__=='__main__':main()
