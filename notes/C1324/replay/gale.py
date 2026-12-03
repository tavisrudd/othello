# (1) alpha(v^perp) proportional to alpha(v) (Gale/association invariance)
# (2) alpha(v) = sum_M sgn(M) perm(A_M(v)) prod_{ab in M}[ab]  (permanent expansion)
import random, itertools
from fractions import Fraction as Fr
def det(M):
    M=[list(map(Fr,r)) for r in M]; n=len(M); d=Fr(1)
    for c in range(n):
        piv=next((r for r in range(c,n) if M[r][c]!=0),None)
        if piv is None: return Fr(0)
        if piv!=c: M[c],M[piv]=M[piv],M[c]; d=-d
        d*=M[c][c]
        for r in range(c+1,n):
            f=M[r][c]/M[c][c]
            for k in range(c,n): M[r][k]-=f*M[c][k]
    return d
def inv(A):
    n=len(A); M=[list(map(Fr,A[i]))+[Fr(int(i==j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        piv=next(r for r in range(c,n) if M[r][c]!=0); M[c],M[piv]=M[piv],M[c]
        pv=M[c][c]; M[c]=[x/pv for x in M[c]]
        for r in range(n):
            if r!=c:
                f=M[r][c]; M[r]=[a-f*b for a,b in zip(M[r],M[c])]
    return [r[n:] for r in M]
def alpha(v,w):  # v: 2m rows in Q^m; w: 2m vectors in Q^2
    n=len(v)
    colsv=[[vi[j]*wi[k] for j in range(len(vi)) for k in range(2)] for vi,wi in zip(v,w)]
    return det([[c[r] for c in colsv] for r in range(n)])
def words(n): return list(itertools.product([(1,0),(0,1)],repeat=n))
def gale(v,m):
    A=v[:m]; B=v[m:]; Ai=inv(A)
    BA=[[sum(Fr(B[i][k])*Ai[k][j] for k in range(m)) for j in range(m)] for i in range(m)]
    top=[[-BA[j][i] for j in range(m)] for i in range(m)]
    return top+[[Fr(int(i==j)) for j in range(m)] for i in range(m)]
def matchings(s):
    if not s: yield []; return
    a=s[0]
    for i in range(1,len(s)):
        for rest in matchings(s[1:i]+s[i+1:]): yield [(a,s[i])]+rest
def perm(M):
    n=len(M); return sum(eval_prod(M,s) for s in itertools.permutations(range(n)))
def eval_prod(M,s):
    r=Fr(1)
    for i,j in enumerate(s): r*=M[i][j]
    return r
def sgn(seq):
    s=1; seq=list(seq)
    for i in range(len(seq)):
        for j in range(i+1,len(seq)):
            if seq[i]>seq[j]: s=-s
    return s
random.seed(5)
for m in (2,3,4):
    n=2*m
    v=[[Fr(random.randint(-5,5)) for _ in range(m)] for _ in range(n)]
    vp=gale(v,m)
    W=words(n)
    a=[alpha(v,w) for w in W]; b=[alpha(vp,w) for w in W]
    i0=next(i for i in range(len(W)) if a[i]!=0); r=b[i0]/a[i0]
    print("m",m,"gale proportional:",all(b[i]==r*a[i] for i in range(len(W))))
    # permanent expansion at random test vectors
    okp=True
    for t in range(5):
        w=[(Fr(random.randint(-4,4)),Fr(random.randint(-4,4))) for _ in range(n)]
        tot=Fr(0)
        for M in matchings(list(range(n))):
            A=[[v[a_][j]*v[b_][j] for j in range(m)] for a_,b_ in M]
            br=Fr(1)
            for a_,b_ in M: br*=w[a_][0]*w[b_][1]-w[a_][1]*w[b_][0]
            tot+=sgn([x for pr in M for x in pr])*perm(A)*br
        okp &= (tot==alpha(v,w) or tot==-alpha(v,w))
        if t==0: s0=(tot==alpha(v,w))
    print("  permanent expansion holds (up to global sign):",okp,"sign +:",s0)
