# 2-adic layers of E (sphere transvections), n=5, parameters S with g=I+SJ, S in Z/2^q. J=2J0.
import itertools, numpy as np, random
from sunset import gram, lattice_basis, chi
n=5;S_,G=gram(n);N=32
H,_=lattice_basis([G[i]+[int(i==j) for j in range(N)] for i in range(N)])
H=[r for r in H if any(r[:N])]
C=np.array([r[N:] for r in H],dtype=object)      # basis of L in generators
G0=np.array(G,dtype=object); J=C.dot(G0).dot(C.T)  # alternating gram in basis
import sympy as sp
Ji=sp.Matrix(J.tolist()).inv()
sg=-1
def coords(a): # coordinates of delta_a: pairing with basis -> solve x^T J = pairings
    pair=[sum(C[k][j]*sg_chi(a,S_[j]) for j in range(N)) for k in range(12)]  # (delta_a, b_k)
    x=sp.Matrix([pair])*Ji; assert all(v.is_integer for v in x); return np.array([int(v) for v in x],dtype=object)
def sg_chi(a,b): return (-1)**((n-2)*(n-1)//2)*chi([q-p for p,q in zip(a,b)])
q=5; MOD=2**q
J=J%MOD; J=np.array(J.tolist(),dtype=np.int64)
def mul(S,R): return (S+R+S@J@R)%MOD
def inv(S): return (-S.T)%MOD
Z=np.zeros((12,12),dtype=np.int64)
iu=[(i,j) for i in range(12) for j in range(i,12)]
def lev(S):
    if not S.any(): return q
    s=0
    while not (S%(2**(s+1))).any(): s+=1
    return s
def vec(S,s): 
    M=(S>>s)&1
    assert (M==M.T).all()
    return sum(1<<k for k,(i,j) in enumerate(iu) if M[i,j])
basis=[{} for _ in range(q)]
def sift(S,add=True):
    S=S%MOD
    while True:
        s=lev(S)
        if s==q: return None
        v=vec(S,s)
        while v:
            p=v.bit_length()-1
            if p in basis[s]:
                S=mul(inv(basis[s][p]),S); s2=lev(S)
                if s2>s: break
                v=vec(S,s)
            else:
                if add: basis[s][p]=S
                return (s,S)
def run(gens):
    queue=list(gens)
    while queue:
        g=queue.pop(); r=sift(g)
        if r is None: continue
        s,S=r
        new=[mul(S,S)]
        for t in range(q):
            if s+t+0>=q: break
            for B in list(basis[t].values()):
                new.append(mul(mul(S,B),mul(inv(S),inv(B))))
        queue+=new
    return [len(b) for b in basis]
vs={a:coords(a) for a in S_}
tr=lambda v:np.array((np.outer(v,v)%MOD).tolist(),dtype=np.int64)
E=run([tr(v) for v in vs.values()])
print('layers of E_2 (claim 30,67,78,78,..):',E,flush=True)
print('extra translates inside E:',all(sift(tr(coords(a)),False) is None for a in [(2,0,0,0,0),(2,1,1,1,1),(-1,0,0,0,0),(2,2,2,2,2),(3,2,2,1,0),(-1,-1,0,-1,0)]))
# U: delta_a -> delta_{a+1}
Cs=np.array([[sum(C[k][j]*coords(tuple(x+1 for x in S_[j]))[l] for j in range(N)) for l in range(12)] for k in range(12)],dtype=object) # rows=image of basis
Ui=sp.Matrix(Cs.tolist()).T  # columns = images
def par(P): # P=I+S Jm with (g x)=x+S J x
    Jf=sp.Matrix((C.dot(G0).dot(C.T)).tolist()); S=(P-sp.eye(12))*Jf.inv()
    return S
for k in range(1,9):
    S=par(Ui**k); ok=all(v.is_integer for v in S)
    msg='not in discriminant kernel'
    if all(v.q%2 for v in S):
        M=np.array([[int(v.p*pow(int(v.q),-1,MOD))%MOD for v in S.row(i)] for i in range(12)],dtype=np.int64)
        msg='2-part param; in E_2: %s'%(sift(M,False) is None)
    print('U^%d'%k,msg)
