import sys, itertools; sys.path.insert(0,'.')
from model import *
from collections import Counter, defaultdict
sP=restrict(s6); cP=restrict(c6)
def gradterms(P):
    out=[]
    for v in y:
        d=sp.Poly(sp.diff(P.as_expr(),v),*y)
        out.append([(int(cf),m) for m,cf in zip(d.monoms(),d.coeffs())])
    return out
GS=gradterms(sP); GC=gradterms(cP)
def ev(terms,pt,p):
    tot=0
    for cf,m in terms:
        t=cf
        for k,e in enumerate(m):
            if e: t*=pt[k]**e
        tot+=t
    return tot%p
def points(p):
    for lead in range(5):
        for rest in itertools.product(range(p),repeat=4-lead):
            yield (0,)*lead+(1,)+rest
def scan(p):
    sing=defaultdict(int)   # member key -> count
    for pt in points(p):
        gs=[ev(t,pt,p) for t in GS]; gc=[ev(t,pt,p) for t in GC]
        if not any(gs) and not any(gc): sing['BASE-sing-both']+=1; continue
        if not any(gs): sing['s']+=1; continue
        if not any(gc): sing['c']+=1; continue
        # dependent?
        if all((gs[i]*gc[j]-gs[j]*gc[i])%p==0 for i in range(5) for j in range(i+1,5)):
            i=next(k for k in range(5) if gc[k]); # a gs + b gc=0 -> member a s + b c with b=-a*gs/gc
            # member t: s + t c singular, t = -gs/gc
            t=(-gs[i]*pow(gc[i],-1,p))%p
            sing[('s+tc',t)]+=1
    return sing
for p in [int(a) for a in sys.argv[1:]]:
    roots=[r for r in range(p) if (r*r-5)%p==0]
    chordal={(r*pow(3,-1,p))%p for r in roots}  # sqrt5 s +- 3c  ~ s + (3/sqrt5)c ; t=3/r
    chordal={(3*pow(r,-1,p))%p for r in roots}
    res=scan(p)
    print("p=%d sqrt5 in F_p:%s chordal t-values:%s"%(p,roots,sorted(chordal)))
    for k,v in sorted(res.items(),key=str): print("   ",k,v,"(chordal)" if isinstance(k,tuple) and k[1] in chordal else "")
