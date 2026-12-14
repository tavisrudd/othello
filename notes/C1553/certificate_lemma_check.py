"""Independent test of the certificate lemma in 'Minimum-Cost Spanning Families under
Multiple Subspace Failures' (Lemma 'seed' + Lemma 'projection'), by brute force on small
random instances over F_q (q prime).  Written from the paper's text only."""
import random, itertools, sys
from math import comb

def rank_mod(rows, q):
    rows=[list(r) for r in rows]; rk=0
    if not rows: return 0
    ncol=len(rows[0])
    for c in range(ncol):
        piv=next((i for i in range(rk,len(rows)) if rows[i][c]%q),None)
        if piv is None: continue
        rows[rk],rows[piv]=rows[piv],rows[rk]
        inv=pow(rows[rk][c],q-2,q); rows[rk]=[v*inv%q for v in rows[rk]]
        for i in range(len(rows)):
            if i!=rk and rows[i][c]%q:
                f=rows[i][c]; rows[i]=[(a-f*b)%q for a,b in zip(rows[i],rows[rk])]
        rk+=1
    return rk

def solve(P, rhs, q):
    """solve P y = rhs (P r x r invertible, columns given), all mod q"""
    r=len(P); M=[[P[j][i] for j in range(r)]+[rhs[i]] for i in range(r)]  # P as list of columns
    for c in range(r):
        piv=next(i for i in range(c,r) if M[i][c]%q)
        M[c],M[piv]=M[piv],M[c]; inv=pow(M[c][c],q-2,q); M[c]=[v*inv%q for v in M[c]]
        for i in range(r):
            if i!=c and M[i][c]%q:
                f=M[i][c]; M[i]=[(a-f*b)%q for a,b in zip(M[i],M[c])]
    return [M[i][r] for i in range(r)]

def irreducible(q,h):
    # brute force: monic degree-h poly with no monic divisor of degree 1..h//2
    def polymod(a,b):
        a=a[:]
        while len(a)>=len(b):
            if a[-1]%q:
                f=a[-1]
                for i in range(len(b)): a[len(a)-len(b)+i]=(a[len(a)-len(b)+i]-f*b[i])%q
            a.pop()
        return a
    for coeffs in itertools.product(range(q),repeat=h):
        f=list(coeffs)+[1]
        ok=True
        for d in range(1,h//2+1):
            for dc in itertools.product(range(q),repeat=d):
                g=list(dc)+[1]
                if not any(polymod(f,g)): ok=False;break
            if not ok:break
        if ok: return f
def field_mul(a,b,f,q):
    h=len(f)-1; res=[0]*(2*h-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): res[i+j]=(res[i+j]+x*y)%q
    for i in range(2*h-2,h-1,-1):
        c=res[i]
        if c:
            for j in range(h+1): res[i-h+j]=(res[i-h+j]-c*f[j])%q
    return res[:h]

def resilient_brute(purch, r, k, q):
    vul=[i for i,p in enumerate(purch) if p['vul']]
    for s in range(0,min(k,len(vul))+1):
        for F in itertools.combinations(vul,s):
            cols=[c for i,p in enumerate(purch) if i not in F for c in p['cols']]
            if rank_mod(cols,q)<r: return False
    return True

def seed_test(purch, r, k, q, b, N):
    """returns (#x in K passing the joint rank test for the paper's polynomial relation, q^h, bound on bad x)"""
    L=N*b; h=1
    while q**h<=L*comb(N,k)*q**(k*b): h+=1
    f=IRR.setdefault((q,h),irreducible(q,h))
    cols=[]; owner=[]; isv=[]
    for i,p in enumerate(purch):
        for c in p['cols']: cols.append(c); owner.append(i); isv.append(p['vul'])
    # pivots: basis of safe span from safe columns, extended by vulnerable columns
    piv=[]; cur=[]
    for pass_v in (False,True):
        for idx,c in enumerate(cols):
            if isv[idx]==pass_v and rank_mod(cur+[c],q)>len(cur): cur.append(c); piv.append(idx)
    assert len(piv)==r
    vpos={}; j=0
    for idx in range(len(cols)):
        if isv[idx]: vpos[idx]=j; j+=1
    nv=j
    # coefficient polynomials: coef[idx] = list of length nv (coefficient of X^j)
    coef={idx:[0]*nv for idx in range(len(cols))}
    P=[cols[i] for i in piv]
    for idx in range(len(cols)):
        if isv[idx] and idx not in piv:
            coef[idx][vpos[idx]]=1
            y=solve(P,[(-v)%q for v in cols[idx]],q)   # pivot coefficients cancelling this column
            for t,pi in enumerate(piv): coef[pi][vpos[idx]]=(coef[pi][vpos[idx]]+y[t])%q
    vul=[i for i,p in enumerate(purch) if p['vul']]
    size=min(k,len(vul)); losses=list(itertools.combinations(vul,size))
    good=0
    for xc in itertools.product(range(q),repeat=h):
        x=list(xc); pw=[[1]+[0]*(h-1)]
        for _ in range(nv-1): pw.append(field_mul(pw[-1],x,f,q))
        rows={idx:[sum(coef[idx][jj]*pw[jj][t] for jj in range(nv))%q for t in range(h)] for idx in range(len(cols)) if isv[idx]}
        ok=True
        for F in losses:
            R=[rows[idx] for idx in range(len(cols)) if owner[idx] in F]
            if rank_mod(R,q)<len(R): ok=False;break
        good+=ok
    return good,q**h,L*comb(N,k)*q**(k*b)
IRR={}
def rand_instance(r,q,b,n,rng):
    purch=[]
    for _ in range(n):
        d=rng.randint(1,b);
        while True:
            cols=[[rng.randrange(q) for _ in range(r)] for _ in range(d)]
            if rank_mod(cols,q)==d: break
        purch.append({'cols':cols,'vul':rng.random()<0.7})
    return purch
if __name__=="__main__":
    rng=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1)
    stats={}
    for trial in range(int(sys.argv[2]) if len(sys.argv)>2 else 400):
        q=rng.choice([2,2,3]); r=rng.randint(1,3); k=rng.randint(1,2); b=rng.randint(1,2) if r>1 else 1
        N=(k+1)*r; n=rng.randint(1,min(N,5))
        purch=rand_instance(r,q,b,n,rng)
        if rank_mod([c for p in purch for c in p['cols']],q)<r: continue
        res=resilient_brute(purch,r,k,q)
        good,tot,bound=seed_test(purch,r,k,q,b,N)
        key=(res,good>0); stats[key]=stats.get(key,0)+1
        if res and good==0: print("COUNTEREXAMPLE (resilient, no x works):",q,r,k,purch)
        if (not res) and good>0: print("COUNTEREXAMPLE (not resilient, certificate passes):",q,r,k,purch)
        if res and tot-good>=bound: print("bad-x count exceeds bound",tot-good,bound)
    print("(resilient, certificate found): counts",stats)
