# char 11: does PSL2(11) (which contains G and fixes the Hankel cubic) preserve the OTHER chordal cubic?
import itertools, random, sympy as sp
p=11
z=sp.symbols('z0:5'); X,Y=sp.symbols('X Y')
binom=[1,4,6,4,1]
def mat_of(g):
    a,b,c,d=g
    cols=[]
    for i in range(5):
        f=sp.expand(binom[i]*(a*X+c*Y)**(4-i)*(b*X+d*Y)**i)  # image of basis quartic C(4,i)X^{4-i}Y^i
        P=sp.Poly(f,X,Y)
        cols.append([ (P.coeff_monomial(X**(4-j)*Y**j)*pow(binom[j],-1,p))%p for j in range(5)])
    return sp.Matrix(cols).T
def mul(g,h):
    a,b,c,d=g; e,f,gg,hh=h
    return ((a*e+b*gg)%p,(a*f+b*hh)%p,(c*e+d*gg)%p,(c*f+d*hh)%p)
def norm(g):  # PSL/PGL normal form: scale so first nonzero entry is 1
    k=next(x for x in g if x); inv=pow(k,-1,p); return tuple((x*inv)%p for x in g)
def gen_group(gens):
    S={norm((1,0,0,1))}; fr=list(S)
    while fr:
        nf=[]
        for g in fr:
            for h in gens:
                k=norm(mul(g,h))
                if k not in S: S.add(k); nf.append(k)
        fr=nf
    return S
SL=[(a,b,c,d) for a in range(p) for b in range(p) for c in range(p) for d in range(p) if (a*d-b*c)%p==1]
random.seed(1)
def order(g):
    e=norm((1,0,0,1)); k=1; h=norm(g)
    while h!=e: h=norm(mul(h,g)); k+=1
    return k
while True:
    s=random.choice(SL); t=random.choice(SL)
    if order(s)==2 and order(t)==3 and order(mul(s,t))==5:
        Gp=gen_group([s,t])
        if len(Gp)==60: break
def gen_exact(gens):
    S={(1,0,0,1)}; fr=list(S)
    while fr:
        nf=[]
        for g in fr:
            for h in gens:
                k=mul(g,h)
                if k not in S: S.add(k); nf.append(k)
        fr=nf
    return S
GpSL=gen_exact([s,t]); print('|binary icosahedral|=',len(GpSL))
PSL=gen_group([(1,1,0,1),(0,p-1,1,0)]); print("|PSL2(11)|=",len(PSL),"|G|=",len(Gp))
Hk=sp.Matrix([[z[0],z[1],z[2]],[z[1],z[2],z[3]],[z[2],z[3],z[4]]]).det()
def act(F,M):
    w=M*sp.Matrix(z); return sp.Poly(sp.expand(F.subs(dict(zip(z,list(w))),simultaneous=True)),*z,modulus=p)
Ms=[mat_of(g) for g in GpSL]
inv=[]
for m in itertools.combinations_with_replacement(range(5),3):
    F=sp.Mul(*[z[i] for i in m]); R=sum((act(F,M).as_expr() for M in Ms),0)
    inv.append(sp.Poly(R,*z,modulus=p))
mons=sorted({mm for P in inv for mm in P.monoms()})
A=sp.Matrix([[int(P.coeff_monomial(mm))%p for mm in mons] for P in inv])
# row reduce mod p to get basis
rref=A.rref(iszerofunc=lambda e: e%p==0, normalize_last=False)
# simpler: pick independent rows mod p greedily
basis=[]
def rank_mod(rows):
    M=sp.Matrix(rows); return M.rank(iszerofunc=lambda e: sp.Integer(e)%p==0) if rows else 0
import copy
def rk(rows):
    # gaussian elim mod p
    R=[list(r) for r in rows]; r=0; ncol=len(R[0]) if R else 0
    for c in range(ncol):
        piv=next((i for i in range(r,len(R)) if R[i][c]%p),None)
        if piv is None: continue
        R[r],R[piv]=R[piv],R[r]; iv=pow(R[r][c],-1,p)
        R[r]=[(v*iv)%p for v in R[r]]
        for i in range(len(R)):
            if i!=r and R[i][c]%p: f=R[i][c]; R[i]=[(R[i][j]-f*R[r][j])%p for j in range(ncol)]
        r+=1
    return r
rows=[]
for i in range(A.rows):
    cand=rows+[list(A.row(i))]
    if rk(cand)>len(rows): rows=cand
print("dim G-invariant cubics mod 11:",len(rows))
HP=sp.Poly(Hk,*z,modulus=p); hv=[int(HP.coeff_monomial(mm))%p for mm in mons]
print("Hankel in pencil:",rk(rows+[hv])==2)
other=next(r for r in rows if rk([hv,r])==2)
F2=sum(c*sp.Mul(*[z[i]**e for i,e in enumerate(mm)]) for c,mm in zip(other,mons))
# singular members of pencil a*H+b*F2 via F_11-point scan
def grads(F): return [sp.lambdify(z,sp.diff(F,v),'math') for v in z]
gH=grads(Hk); gF=grads(F2)
pts=[(0,)*l+(1,)+r for l in range(5) for r in itertools.product(range(p),repeat=4-l)]
from collections import Counter
cnt=Counter()
for pt in pts:
    a=[int(f(*pt))%p for f in gH]; b=[int(f(*pt))%p for f in gF]
    if not any(b): cnt['F2']+=1; continue
    if all((a[i]*b[j]-a[j]*b[i])%p==0 for i in range(5) for j in range(i+1,5)):
        i=next(k for k in range(5) if b[k]); t=(-a[i]*pow(b[i],-1,p))%p; cnt[t]+=1  # H + t F2 singular
print("singular F_11-point counts per member H + t*F2 (t=0 is Hankel):",dict(cnt))
ch=[t for t,v in cnt.items() if v==12 and t!=0]
print("other chordal t:",ch)
H2=Hk+ch[0]*F2
gensPSL=[(1,1,0,1),(0,p-1,1,0)]; gensPGL=gensPSL+[(2,0,0,1)]
for name,g in [('T=[[1,1],[0,1]]',(1,1,0,1)),('S=[[0,-1],[1,0]]',(0,p-1,1,0)),('D=diag(2,1) (PGL)',(2,0,0,1))]:
    M=mat_of(g); img=act(H2,M); base=sp.Poly(H2,*z,modulus=p)
    # projective invariance: img = lambda * base
    mm=base.monoms()[0]; lam=(int(img.coeff_monomial(mm))*pow(int(base.coeff_monomial(mm)),-1,p))%p
    print("  ",name,"preserves other chordal cubic:", (img - base*lam).is_zero)
# common stabilizer within PSL2(11)
stab=0
for g in PSL:
    M=mat_of(g); img=act(H2,M); base=sp.Poly(H2,*z,modulus=p)
    mm=base.monoms()[0]; lam=(int(img.coeff_monomial(mm))*pow(int(base.coeff_monomial(mm)),-1,p))%p
    if (img-base*lam).is_zero: stab+=1
print("|Stab_PSL2(11)(other chordal)| =",stab)
