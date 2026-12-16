import numpy as np, itertools, math
from scipy.optimize import linprog
from scipy.stats import binom
rng=np.random.default_rng(1)
def center(P):
    n,k=P.shape  # vars q(k), m(n,k)<=min ; maximize c
    nv=k+n*k+1; A=[];b=[]
    for t in range(n):
        for x in range(k):
            r=np.zeros(nv); r[k+t*k+x]=1; r[x]=-1; A.append(r);b.append(0)
        r=np.zeros(nv); r[k+t*k:k+t*k+k]=-1; r[-1]=1; A.append(r); b.append(0)
    ub=[(0,1)]*k+[(0,P[t,x]) for t in range(n) for x in range(k)]+[(0,1)]
    c=np.zeros(nv); c[-1]=-1
    Aeq=np.zeros((1,nv)); Aeq[0,:k]=1
    r=linprog(c,A_ub=np.array(A),b_ub=b,A_eq=Aeq,b_eq=[1],bounds=ub,method='highs'); return 1+r.fun
tv=lambda p,q: .5*abs(p-q).sum()
def path(P):
    n=len(P);best=0;bk=1
    for k in range(1,n+1):
        for s in itertools.combinations(range(n),k):
            v=sum(tv(P[a],P[b]) for a,b in zip(s,s[1:]))/k
            if v>best+1e-12: best=v;bk=k
    return best,bk
bad=0;mk=0;cnt=0
while cnt<150:
    n=rng.integers(2,8);k=rng.integers(2,6)
    # random unimodal columns then try to normalise: rejection via mixture: last column absorbs, check unimodal
    P=np.zeros((n,k))
    for x in range(k):
        pk=rng.integers(0,n); v=np.sort(rng.random(n)**3)
        l=np.sort(rng.random(pk+1)**2); r=np.sort(rng.random(n-pk)**2)[::-1]
        c=np.r_[l[:-1],max(l[-1],r[0]),r[1:]]; P[:,x]=c
    P/=P.sum(1,keepdims=True)
    uni=all(P[t,x]>=min(P[:t+1,x].max(),P[t:,x].max())-1e-12 for x in range(k) for t in range(n))
    if not uni: continue
    cnt+=1
    R=center(P);p,bk=path(P); mk=max(mk,bk)
    if abs(R-p)>1e-7: bad+=1;print('BAD',n,k,R,p)
    if bk>k: print('witness longer than outcomes')
print('path theorem trials',cnt,'bad',bad,'max witness len',mk)
def W(i,j,m,a,b):
    f=lambda t: binom.cdf(j-1,m,t)-binom.cdf(i-1,m,t)
    if i==0 and j==m+1: return 1.
    if i==0: return f(a)
    if j==m+1: return f(b)
    y=(math.lgamma(m)-math.lgamma(i)-math.lgamma(m-i+1)-(math.lgamma(m)-math.lgamma(j)-math.lgamma(m-j+1)))/(j-i)
    return f(min(b,max(a,1/(1+math.exp(-y)))))
def part(m,a,b):
    N=m+1; V={0:{0:0.}}; best=(-1,0); prev=np.full(N+1,-np.inf);prev[0]=0
    WW=np.array([[W(i,j,m,a,b) if i<j else -np.inf for j in range(N+1)] for i in range(N+1)])
    for h in range(1,N+1):
        prev=(prev[:,None]+WW).max(0); r=(prev[N]-1)/h
        if r>best[0]+1e-13: best=(r,h)
    return best
print('m=3',part(3,0,1),7/12)
for m,a,b in [(1,0,1),(2,0,1),(3,0,1),(5,0,1),(8,0,1),(8,.2,.7),(12,.05,.6),(10,.4,.45)]:
    g=np.linspace(a,b,81); P=np.array([binom.pmf(np.arange(m+1),m,t) for t in g])
    print(m,a,b,'LP(grid)',round(center(P),6),'partition',part(m,a,b))
for m in (50,200,800):
    r=part(m,0,1); print(m,'overlap',1-r[0],'asym',2*math.sqrt(math.log(m))/(math.pi*math.sqrt(m)),'ratio',(1-r[0])/(2*math.sqrt(math.log(m))/(math.pi*math.sqrt(m))))
