import numpy as np, math
from scipy.optimize import linprog, brentq
from scipy.sparse import lil_matrix, csr_matrix
from scipy.stats import binom, norm
def known(N,a,ps):
    P=np.array([binom.pmf(np.arange(N+1),N,p) for p in ps]); n,k=P.shape
    # vars g(k), K(n,k), M(n,k), c
    nv=k+2*n*k+1; rows=[];cols=[];dat=[];b=[];r=0
    def add(es,rhs):
        nonlocal r
        for c,v in es: rows.append(r);cols.append(c);dat.append(v)
        b.append(rhs); r+=1
    er=[];ec=[];ed=[]
    for t in range(n):
        for x in range(k):
            K=k+t*k+x; M=k+n*k+t*k+x
            add([(x,1),(K,-1)],0); add([(K,1),(x,-a)],0); add([(M,1),(K,-1)],0)
            er.append(t);ec.append(K);ed.append(1)
        add([(nv-1,1)]+[(k+n*k+t*k+x,-1) for x in range(k)],0)
    A=csr_matrix((dat,(rows,cols)),shape=(r,nv)); Ae=csr_matrix((ed,(er,ec)),shape=(n,nv))
    ub=[(0,1)]*(k+n*k)+[(0,P[t,x]) for t in range(n) for x in range(k)]+[(0,1)]
    c=np.zeros(nv);c[-1]=-1
    s=linprog(c,A_ub=A,b_ub=b,A_eq=Ae,b_eq=np.ones(n),bounds=ub,method='highs'); return -s.fun
ps=sorted(set(np.linspace(0,1,73))|{1/3,2/3,.5})
for a in (1,2,5,10,53/5,12,30): print('N=3 a',a,'LP risk',round(1-known(3,a,ps),6),'formula',round(max(7/(4*(a+2)),17/(9*(a+3))),6))
F=lambda c: 2*norm.sf(R(c))+2*R(c)*c if c<norm.pdf(0) else 1.
R=lambda c: math.sqrt(-2*math.log(c*math.sqrt(2*math.pi)))
def Binf(l):
    x=brentq(lambda x:1-x-F(l*x),1e-12,1-1e-12); return 1-x
lam=1.
for N in (25,50,100): print('known N',N,known(N,lam*math.pi*math.sqrt(N),np.sin(np.linspace(0,math.pi/2,61))**2),'limit',Binf(lam))
# sample model N=3,n=3 exact LP check of privacy def skipped; radial limit d=1
def BC(C,lam,S=8,m=1600):
    z=(np.arange(m)+.5)*S/m; dz=S/m  # half line symmetric
    G=(norm.pdf((z[:,None]-z[None])*math.sqrt(C))+norm.pdf((z[:,None]+z[None])*math.sqrt(C)))*math.sqrt(C)*dz
    m1=m; nv=2*m1+1 # f, M, h
    from scipy.sparse import bmat, identity, csr_matrix
    I=identity(m1)
    G[G<1e-14]=0
    A=bmat([[-csr_matrix(G),I,None],[I,None,-csr_matrix(np.ones((m1,1)))]]).tocsr()
    from scipy.sparse import vstack
    A=vstack([A,csr_matrix(np.r_[np.full(m1,2*dz),np.zeros(m1),1/lam])]).tocsr()
    b=np.r_[np.zeros(2*m1),1]
    c=np.r_[np.zeros(m1),np.full(m1,-2*dz),0]
    s=linprog(c,A_ub=A,b_ub=b,bounds=[(0,None)]*m1+[(0,p) for p in norm.pdf(z)]+[(0,None)],method='highs')
    f=s.x[:m1];h=s.x[-1]; on=f>h/2; e=np.flatnonzero(np.diff(on.astype(int))); return -s.fun,h,[round((i+1)*dz,2) for i in e]
for C in (1,1.5,2,4): print('C',C,BC(C,1.0,m=500))
print('Cinf',Binf(1.0))
