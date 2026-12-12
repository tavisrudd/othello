import sys, random, itertools
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collapse_allq import GF
q=int(sys.argv[1]); F=GF(q); p=F.p
A,M,N,I=F.add,F.mul,F.neg,F.inv
def vadd(x,y): return tuple(A[a][b] for a,b in zip(x,y))
def vsc(t,x): return tuple(M[t][a] for a in x)
def vsub(x,y): return vadd(x,vsc(N[1],y))
def dot(n,x):
    s=0
    for a,b in zip(n,x): s=A[s][M[a][b]]
    return s
def norm(v):
    i=next(j for j in range(3) if v[j]); t=I[v[i]]; return vsc(t,v), v[i]  # v = v[i]*P
vecs=[v for v in itertools.product(range(q),repeat=3) if any(v)]
pts=sorted({norm(v)[0] for v in vecs}); pidx={P:i for i,P in enumerate(pts)}
lines=pts  # normal covectors
def piv(P): return next(j for j in range(3) if P[j])
E=[(1,0,0),(0,1,0),(0,0,1)]
def comp(P): j=piv(P); return [E[k] for k in range(3) if k!=j]
def Lpts(n): return [P for P in pts if dot(n,P)==0]
def Lbasis(n): ps=Lpts(n); return ps[0],ps[1]
def coords(n,x):
    x0,y0=Lbasis(n)
    for s in range(q):
        for r in range(q):
            if vadd(vsc(s,x0),vsc(r,y0))==x: return s,r
def tau(a,x,sign=1):  # x+sign*phi(x)a
    return vadd(x,vsc(M[x[2]][1 if sign==1 else N[1]],a))
def gk(n,x):  # kappa rep (vector)
    x0,y0=Lbasis(n); s,r=coords(n,x)
    return tuple(F.cw[M[s][x0[i]]][M[r][y0[i]]] for i in range(3))
def hval(H,x):  # H: dict P->vector
    P,t=norm(x); return vsc(t,H[P])
def randH(zeroW_phi=True):
    H={}
    for P in pts:
        v=tuple(random.randrange(q) for _ in range(3))
        if P[2]==0 and zeroW_phi: v=(v[0],v[1],0)
        H[P]=v
    return H
def mkword(c,R):  # gamma(n,x) vector rep of c*kappa + delta R
    return lambda n,x: vadd(vsc(c,gk(n,x)), hval(R,x) if R else (0,0,0))
def act(g,ginv,gam):  # (g.w)_L(x)= g gam_{g^-1 L}(g^-1 x)
    def f(n,x):
        n2=norm(tuple(dot(n,g(e)) for e in E))[0] # n o g
        y=ginv(x); return g(gam(n2,y))
    return f
def solve(rows,rhs,nv):
    R=[r[:]+[b] for r,b in zip(rows,rhs)]; piv_=[];r0=0
    for c in range(nv):
        pr=next((i for i in range(r0,len(R)) if R[i][c]),None)
        if pr is None: continue
        R[r0],R[pr]=R[pr],R[r0]; iv=I[R[r0][c]]; R[r0]=[M[iv][z] for z in R[r0]]
        for i in range(len(R)):
            if i!=r0 and R[i][c]:
                f=R[i][c]; R[i]=[A[z][M[N[f]][y]] for z,y in zip(R[i],R[r0])]
        piv_.append(c); r0+=1
    if any(R[i][nv] for i in range(r0,len(R))): return None,None
    sol=[0]*nv
    for i,c in enumerate(piv_): sol[c]=R[i][nv]
    return sol, nv-len(piv_)
def run(gam,a,relax=False,kd=0):
    nP=len(pts); nv=2*nP+(2 if relax else 1)
    b=(0,1,0) if a[1]==0 else (1,0,0)
    def hcoef(n,x):  # coefficient row for n_L(h(x))
        P,t=norm(x); row=[0]*nv; i=pidx[P]
        for k,c in enumerate(comp(P)): row[2*i+k]=M[t][dot(n,c)]
        return row
    ta=lambda x:tau(a,x); tai=lambda x:tau(a,x,-1)
    tw=act(ta,tai,gam)
    rows=[];rhs=[]
    for P in pts:
        if P[2]==0:
            for k in range(2): r=[0]*nv; r[2*pidx[P]+k]=1; rows.append(r); rhs.append(0)
    for n in lines:
        x0,y0=Lbasis(n)
        D=lambda x: A[dot(n,gam(n,x))][N[dot(n,tw(n,x))]]
        for s in F.nonzero:
            for r in F.nonzero:
                x=vadd(vsc(s,x0),vsc(r,y0))
                row=[A[A[u][M[N[s]][v]]][M[N[r]][z]] for u,v,z in zip(hcoef(n,x),hcoef(n,x0),hcoef(n,y0))]
                rows.append(row); rhs.append(A[A[D(x)][M[N[s]][D(x0)]]][M[N[r]][D(y0)]])
        if dot(n,a)==0 and n!=(0,0,1):  # affine L through a
            for x in vecs:
                if dot(n,x): continue
                row=hcoef(n,x); ph=x[2]
                # - phi(x) n(v)
                row[2*nP]=A[row[2*nP]][M[N[ph]][dot(n,b)]]
                if relax: row[2*nP+1]=A[row[2*nP+1]][M[N[ph]][dot(n,E[2])]]
                g0=gam
                val=A[A[dot(n,g0(n,tai(x)))][N[dot(n,g0(n,x))]]][M[N[ph]][dot(n,g0(n,a))]]
                rows.append(row); rhs.append(N[val])
    sol,null=solve(rows,rhs,nv)
    if sol is None: return None,null
    H={P:vadd(vsc(sol[2*i],comp(P)[0]),vsc(sol[2*i+1],comp(P)[1])) for i,P in enumerate(pts)}
    if kd:
        H={P:vadd(H[P],vsc(M[kd][P[2]],E[2])) for P in pts}
    # p-th power: k(x)=sum_i tau^i h(tau^-i x)
    def k(x):
        s=(0,0,0); y=x
        for i in range(p):
            hv=hval(H,y); z=hv
            for _ in range(i): z=ta(z)
            s=vadd(s,z); y=tai(y)
        return s
    ts=set()
    for x in vecs:
        if x[2]!=1: continue
        kx=k(x)  # mod x, compare with t*a mod x
        cand=[t for t in range(q) if all(c==0 for c in cross(vsub(kx,vsc(t,a)),x))]
        ts.add(tuple(cand))
    return ts,null
def cross(u,v):
    return (A[M[u[1]][v[2]]][N[M[u[2]][v[1]]]],A[M[u[2]][v[0]]][N[M[u[0]][v[2]]]],A[M[u[0]][v[1]]][N[M[u[1]][v[0]]]])
random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1)
for a in [(1,0,0),(1,1,0)] if q>2 else []:
  for c in [0,1,F.prim]:
    for withR in [False,True]:
        R=randH() if withR else None
        g=mkword(c,R)
        print('a',a,'c',c,'R',withR,'strict',run(g,a), 'relax',run(g,a,True),'relax+Kd',run(g,a,True,1))
