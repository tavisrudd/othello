# own packing test: accepted k interval == bracket set, for all reserved multisets
import itertools, math
from collections import defaultdict
def upper(N,J,Q,D,r):
    if r==D: return J//r
    M=D-r;C=max(0,Q-r*J);q,h=divmod(C,M*D); b=0
    while b*(b+r)<h: b+=1
    return (J-(q*M+b))//r
from fractions import Fraction as F
def real_up(N,J,Q,D,r):
    mu,nu=F(J,N),F(Q,N)
    if D==1: return N*mu
    if nu<=r*mu:
        if mu==r: return F(N)
        if r==1: return N*mu
        y=(r*mu-nu)/(r-mu); i=min(r-2,math.floor(y)); return N*(nu-(2*i+1)*mu+i*(i+1))/((r-i)*(r-i-1))
    if nu<=(r+D)*mu-r*D: return F(N)
    return N*(1-(nu-(r+D)*mu+r*D)/(r*D))
def ub(N,J,Q,D,r): return min(math.floor(real_up(N,J,Q,D,r)),upper(N,J,Q,D,r))
bad=0;c=0;gap=defaultdict(int)
for D in range(1,8):
    for N in range(1,6):
        fam=defaultdict(list)
        for xs in itertools.combinations_with_replacement(range(D+1),N): fam[sum(xs)].append(xs)
        for J,L in fam.items():
            for r in range(1,D+1):
                rng=defaultdict(lambda:[10**9,-1])
                for xs in L:
                    k=sum(x>=r for x in xs);q=sum(x*x for x in xs); a=rng[k]; a[0]=min(a[0],q);a[1]=max(a[1],q)
                for Q in {sum(x*x for x in xs) for xs in L}:
                    true={k for k,(lo,hi) in rng.items() if lo<=Q<=hi}
                    U=ub(N,J,Q,D,r); Lw=N-ub(N,D*N-J,D*D*N-2*D*J+Q,D,D-r+1)
                    c+=1; bad+= true!=set(range(Lw,U+1))
                    if r==1: gap[D]=max(gap[D],math.floor(real_up(N,J,Q,D,r))-U)
print('packing records',c,'bad',bad,'max gain r=1',dict(gap),'G_D',{D:(D-2+(D-1)**2//4)//D for D in range(2,8)})
