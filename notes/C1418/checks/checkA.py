import sys; sys.path.insert(0,'.')
from model import *
assert S*S==5*sp.eye(6)
# two-graph invariance: G preserves sigma, tau negates it
for g in G:
    assert all(sigma(tuple(sorted(g[t] for t in T)))==sigma(T) for T in TRIPLES)
assert all(sigma(tuple(sorted(TAU[t] for t in T)))==-sigma(T) for T in TRIPLES)
print("A1 Paley S^2=5I; sigma G-invariant; outer tau negates sigma: OK")
# dim of G-invariant cubics on augmentation (Reynolds over Q)
mons=[m for m in itertools.combinations_with_replacement(range(6),3)]
def act(g,F): return F.subs({x[i]:x[g[i]] for i in range(6)},simultaneous=True)
imgs=[]
for m in itertools.combinations_with_replacement(range(5),3):
    F=sp.Mul(*[y[i] for i in m])
    # lift: y_i = x_i on hyperplane; average over G acting on x then restrict
    Fx=F.subs({y[i]:x[i] for i in range(5)})
    R=sum(act(g,Fx) for g in G)
    imgs.append(restrict(R))
allm=sorted(set(mm for P in imgs for mm in P.monoms()))
M=sp.Matrix([[P.coeff_monomial(mm) for mm in allm] for P in imgs])
print("A2 dim Sym^3(A0*)^G over Q =",M.rank())
cP=restrict(c6); sP=restrict(s6)
M2=sp.Matrix([[P.coeff_monomial(mm) for mm in allm] for P in imgs+[cP,sP]])
print("   rank with c,s appended =",M2.rank(), "; c,s independent:", sp.Matrix([[cP.coeff_monomial(mm) for mm in allm],[sP.coeff_monomial(mm) for mm in allm]]).rank()==2)
# tau action: s fixed, c negated
print("   tau*s==s:",sp.expand(act(TAU,s6)-s6)==0," tau*c==-c:",sp.expand(act(TAU,c6)+c6)==0)
r=sp.sqrt(5)
# cross frame: det(V_T) det(V'_T) proportional to sigma_T
P=(sp.eye(6)+S/r)/2; Pp=(sp.eye(6)-S/r)/2
V=sp.Matrix.hstack(*P.columnspace()).T     # 3x6? columnspace gives columns of P: rows of V are basis... use coordinates
# coordinates of v_i=P e_i in basis of colspace: solve
B1=sp.Matrix.hstack(*P.columnspace()); B2=sp.Matrix.hstack(*Pp.columnspace())
C1=(B1.T*B1).inv()*B1.T*P; C2=(B2.T*B2).inv()*B2.T*Pp
vals=set()
for T in TRIPLES:
    d=sp.simplify(C1[:,list(T)].det()*C2[:,list(T)].det()/sigma(T)); vals.add(d)
print("B cross-frame det(V_T)det(V'_T)/sigma_T takes values:",vals)
# Segre nodes / frame points: is c singular at 10-orbit? s at frame points?
def grad_mod1(F,pt):
    g=[sp.diff(F,xi).subs(dict(zip(x,pt))) for xi in x]
    return [gi-g[5] for gi in g]  # zero iff gradient prop. to (1,..,1)
seg=(1,1,1,-1,-1,-1); fr=tuple(1-6*(i==0) for i in range(6))
print("C grad s at Segre node mod 1:",grad_mod1(s6,seg)," grad c at Segre node mod 1:",grad_mod1(c6,seg))
print("  grad c at frame pt mod 1:",grad_mod1(c6,fr)," grad s at frame pt mod1:",grad_mod1(s6,fr))
print("  values: s(frame)=",s6.subs(dict(zip(x,fr)))," c(segre node)=",c6.subs(dict(zip(x,seg))))
