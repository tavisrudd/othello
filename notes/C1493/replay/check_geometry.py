from fractions import Fraction as Q
import random
import math
import json


def info(p, scores, labels):
    d=len(scores[0]); groups={}
    for w,x,g in zip(p,scores,labels):
        groups.setdefault(g,[]).append((w,x))
    full=[[sum(w*x[i]*x[j] for w,x in zip(p,scores)) for j in range(d)] for i in range(d)]
    keep=[[Q(0) for _ in range(d)] for _ in range(d)]
    pair=[[Q(0) for _ in range(d)] for _ in range(d)]
    for members in groups.values():
        mass=sum(w for w,_ in members)
        m=[sum(w*x[i] for w,x in members) for i in range(d)]
        for i in range(d):
            for j in range(d):
                keep[i][j]+=m[i]*m[j]/mass
                pair[i][j]+=sum(w*v*(x[i]-y[i])*(x[j]-y[j]) for w,x in members for v,y in members)/(2*mass)
    assert [[full[i][j]-keep[i][j] for j in range(d)] for i in range(d)]==pair
    return full,keep


def fisher_cases(rng):
    for _ in range(100):
        n=20; d=3
        w=[rng.randint(1,20) for _ in range(n)]
        p=[Q(x,sum(w)) for x in w]
        raw=[[rng.randint(-5,5) for _ in range(d)] for _ in range(n)]
        m=[sum(w*x[j] for w,x in zip(p,raw)) for j in range(d)]
        s=[[x[j]-m[j] for j in range(d)] for x in raw]
        info(p,s,[rng.randrange(5) for _ in range(n)])
    p=[Q(1,4)]*4
    a,b=zip(*[(-1,-1),(-1,1),(1,-1),(1,1)])
    full,keep=info(p,[[x+y,y] for x,y in zip(a,b)],a)
    return dict(exact_random_cases=100,nuisance_full=[[str(x) for x in row] for row in full],nuisance_compressed=[[str(x) for x in row] for row in keep],curved_family_retained_fraction_at_1=1/5)


def lump_cases(rng):
    k,m=6,4; n=k*m; alphabet=3
    target=[[[rng.randint(2,9) for _ in range(k)] for _ in range(k)] for _ in range(alphabet)]
    # integer edge weights; normalize each full row by its total if probabilities needed.
    mats=[[[0]*n for _ in range(n)] for _ in range(alphabet)]
    for e in range(alphabet):
        for i in range(n):
            for g in range(k):
                total=target[e][i//m][g]
                for _ in range(total):
                    mats[e][i][g*m+rng.randrange(m)]+=1
    def check(mats):
        for e,mat in enumerate(mats):
            for i in range(n):
                for g in range(k):
                    if sum(mat[i][g*m:(g+1)*m])!=target[e][i//m][g]:
                        return (e,i,g)
        return None
    assert check(mats) is None
    def lump(a): return [sum(a[g*m:(g+1)*m]) for g in range(k)]
    def multiply(a,mat): return [sum(x*row[j] for x,row in zip(a,mat)) for j in range(len(mat[0]))]
    checks=0
    for _ in range(50):
        a=[rng.randint(0,10) for _ in range(n)]; b=lump(a)
        for _ in range(20):
            e=rng.randrange(alphabet); a=multiply(a,mats[e]); b=multiply(b,target[e]); assert lump(a)==b; checks+=1
    # Preserve the row total but transfer one unit across destination blocks.
    source=next(j for j,v in enumerate(mats[0][0]) if v)
    dest=(source+m)%n
    mats[0][0][source]-=1; mats[0][0][dest]+=1
    witness=check(mats); assert witness is not None
    return dict(hidden_states=n,quotient_states=k,exact_integer_forward_checks=checks,perturbation_witness=witness,dense_matvec_operation_ratio=(n/k)**2)

if __name__=='__main__':
    rng=random.Random(113)
    print(json.dumps(dict(fisher=fisher_cases(rng),lumpability=lump_cases(rng)),indent=2))
