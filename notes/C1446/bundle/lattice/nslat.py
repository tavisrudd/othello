# C1446: Neron-Severi lattice of Y = X/S5 from the u-fibration (III*, I6, I4, I3, I2; Z/2) and Kneser neighbours of its frame.
# Ergodis has no lattice short-vector/HNF kernel; PARI (cypari2) is used for mathnf/qfminim.
import itertools, sys, collections
import cypari2
pari=cypari2.Pari(); pari.allocatemem(256*10**6, 512*10**6, silent=True)  # hard PARI stack cap
def curves():
    N=[]; E={}
    def edge(a,b,m=1): E[(a,b)]=m; E[(b,a)]=m
    def cyc(nm,n):
        for i in range(n): N.append((nm,i))
        for i in range(n): edge((nm,i),(nm,(i+1)%n))
    cyc('Th',6); cyc('Ph',4); cyc('Xi',3)
    N+= [('Ps',0),('Ps',1)]; edge(('Ps',0),('Ps',1),2)
    lam=[('la',i) for i in range(8)]; N+=lam
    for i in range(6): edge(lam[i],lam[i+1])
    edge(lam[3],lam[7])
    N+=['O','T']
    for v in [('Th',0),('Ph',0),('Ps',0),('Xi',0),lam[0]]: edge('O',v)
    for v in [('Th',3),('Ph',2),('Ps',0),('Xi',0),lam[6]]: edge('T',v)
    I=lambda a,b: -2 if a==b else E.get((a,b),0)
    return N,I
def build():
    N,I=curves()
    drop={('Ph',0),('Ps',0),('Xi',0),('la',0),'T'}
    B0=[c for c in N if c not in drop]
    G0=pari.matrix(20,20,[I(a,b) for a in B0 for b in B0])
    assert G0.matdet()!=0
    Ginv=G0**-1
    cols=[]
    for c in N:
        v=pari.matrix(20,1,[I(c,b) for b in B0]); cols.append(Ginv*v)
    M=pari.matconcat(cols)            # 20 x 25 rational
    den=M.denominator(); H=(M*den).mathnf()   # basis of lattice, scaled by den
    Bm=H/den
    G=Bm.mattranspose()*G0*Bm
    Binv=Bm**-1
    coords={c:Binv*cols[i] for i,c in enumerate(N)}
    return N,I,G,coords
def rootsys(Gneg):
    # Gneg: negative definite Gram; returns sorted list of (rank,#roots) per irreducible component
    Gp=-Gneg
    r=pari.qfminim(Gp,2,None,2) if False else pari.qfminim(Gp,2)
    V=r[2]; n=len(V)
    if n==0: return []
    vs=[V[i] for i in range(n)]
    # adjacency via inner products
    GV=[Gp*v for v in vs]
    import networkx as nx
    g=nx.Graph(); g.add_nodes_from(range(n))
    for i in range(n):
        for j in range(i+1,n):
            if (vs[i].mattranspose()*GV[j])[0]!=0: g.add_edge(i,j)
    out=[]
    for cc in nx.connected_components(g):
        cc=list(cc); m=pari.matconcat([vs[i] for i in cc]); out.append((int(m.matrank()),2*len(cc)))
    return sorted(out)
TYPES={}
for n in range(1,20): TYPES[(n,n*(n+1))]='A%d'%n
for n in range(4,20): TYPES[(n,2*n*(n-1))]='D%d'%n
TYPES[(6,72)]='E6';TYPES[(7,126)]='E7';TYPES[(8,240)]='E8'
def tname(rs): return '+'.join(TYPES.get(t,str(t)) for t in rs)
def frame(G,F,Op):

    r1=F.mattranspose()*G; r2=Op.mattranspose()*G; A=pari.matrix(2,20,[int(r1[0,j]) for j in range(20)]+[int(r2[0,j]) for j in range(20)])
    Wb=A.matkerint()
    return Wb, Wb.mattranspose()*G*Wb
def neighbours2(GW, want=None, report=None):
    n=18; hist=collections.Counter(); found=[]
    GWl=[[int(GW[i,j]) for j in range(n)] for i in range(n)]
    for bits in range(1,1<<n):
        e=[(bits>>i)&1 for i in range(n)]
        idx=[i for i in range(n) if e[i]]
        nn=sum(GWl[i][j] for i in idx for j in idx)
        if nn%4: continue
        k=(-nn//4)
        g=[sum(GWl[i][j] for j in idx)%2 for i in range(n)]
        gens=[]
        if any(g):
            i0=g.index(1)
            for j in range(n):
                if j==i0: v=[0]*n; v[i0]=4
                else:
                    v=[0]*n; v[j]=2; v[i0]=-2*g[j]
                gens.append(v)
            x1=[0]*n
            if k%2: x1[i0]=2
            gens.append([x1[i]-e[i] for i in range(n)])
        else:
            if k%2: continue
            for j in range(n):
                v=[0]*n; v[j]=2; gens.append(v)
            gens.append([-e[i] for i in range(n)])
        M=pari.matrix(n,len(gens),[gens[c][r] for r in range(n) for c in range(len(gens))])
        H=M.mathnf()
        Gn=H.mattranspose()*GW*H/4
        cnt=int(pari.qfminim(-Gn,2)[0])
        hist[cnt]+=1
        if want is not None and cnt in want: found.append((bits,cnt))
    return hist,found
if __name__=="__main__":
    N,I,G,coords=build()
    print('det NS',G.matdet())
    F=sum((coords[('Th',i)] for i in range(1,6)),coords[('Th',0)])
    Op=coords['O']+F
    Wb,GW=frame(G,F,Op)
    print('det W',GW.matdet(),'roots W',tname(rootsys(GW)))
    hist,found=neighbours2(GW,want={174})
    print(sorted(hist.items()))
    for bits,cnt in found[:20]:
        print('cand',bits)
