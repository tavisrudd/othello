# C1446: affine Dynkin configurations among the fibre components and sections O,T of the u-fibration of Y.
# FF = intersection with the old fibre; dis = (nodes, edges, max degree, #degree-3 nodes) of each disjoint component.
# usage: uv run --with networkx python fibration_search.py | sort | uniq -c
import itertools, networkx as nx
from networkx.algorithms import isomorphism as iso
G=nx.Graph()
def cyc(name,n):
    for i in range(n): G.add_edge((name,i),(name,(i+1)%n))
cyc('Th',6); cyc('Ph',4); cyc('Xi',3)
G.add_node(('Ps',0)); G.add_node(('Ps',1))   # double edge handled separately
lam=[('la',i) for i in range(8)]
for i in range(6): G.add_edge(lam[i],lam[i+1])
G.add_edge(lam[3],lam[7])
O='O';T='T'
for v in [('Th',0),('Ph',0),('Ps',0),('Xi',0),lam[0]]: G.add_edge(O,v)
for v in [('Th',3),('Ph',2),('Ps',0),('Xi',0),lam[6]]: G.add_edge(T,v)
dbl={frozenset([('Ps',0),('Ps',1)])}
def I(a,b):
    if a==b: return -2
    if frozenset([a,b]) in dbl: return 2
    return 1 if G.has_edge(a,b) else 0
oldF={('Th',i):1 for i in range(6)}
def templ(kind,n=None):
    H=nx.Graph(); m={}
    if kind=='E6':
        H.add_edges_from([(0,1),(1,2),(0,3),(3,4),(0,5),(5,6)]); m={0:3,1:2,2:1,3:2,4:1,5:2,6:1}
    if kind=='E7':
        H.add_edges_from([(0,1),(1,2),(2,3),(0,4),(4,5),(5,6),(0,7)]); m={0:4,1:3,2:2,3:1,4:3,5:2,6:1,7:2}
    if kind=='E8':
        H.add_edges_from([(0,1),(0,2),(2,3),(0,4),(4,5),(5,6),(6,7),(7,8)]); m={0:6,1:3,2:4,3:2,4:5,5:4,6:3,7:2,8:1}
    if kind=='D':
        # D~n: n+1 nodes, chain 0..n-4... 
        k=n-3  # chain length of mult-2 nodes
        for i in range(k-1): H.add_edge(i,i+1)
        H.add_edges_from([(0,'a'),(0,'b'),(k-1,'c'),(k-1,'d')]); m={i:2 for i in range(k)}; m.update({'a':1,'b':1,'c':1,'d':1})
        if k==1: H.add_node(0)
    if kind=='A':
        for i in range(n): H.add_edge(i,(i+1)%n)
        m={i:1 for i in range(n)}
    return H,m
nodes=list(G.nodes())
seen=set()
kinds=[('E6',None),('E7',None),('E8',None)]+[('D',n) for n in range(4,17)]+[('A',n) for n in range(3,14)]
for kind,n in kinds:
    H,m=templ(kind,n)
    GM=iso.GraphMatcher(G,H)
    for mp in GM.subgraph_isomorphisms_iter():
        mult={g:m[h] for g,h in mp.items()}
        key=frozenset(mult.items())
        if key in seen: continue
        seen.add(key)
        if any(frozenset(p) in dbl for p in itertools.combinations(mult,2)): continue
        dot=lambda v: sum(c*I(v,s) for s,c in mult.items())
        if any(dot(s)!=0 for s in mult): continue
        FF=sum(c*sum(I(s,t) for t in oldF) for s,c in mult.items())  # F'.F_u via Theta fibre
        FF=sum(c for s,c in mult.items() if s in (O,T))
        rest=[v for v in nodes if v not in mult]
        dis=[v for v in rest if dot(v)==0]; sec=[v for v in rest if dot(v)==1]
        D=G.subgraph(dis)
        sh=[]
        for cc in nx.connected_components(D):
            h=D.subgraph(cc); dg=sorted(dict(h.degree()).values(),reverse=True)
            sh.append((len(cc),h.number_of_edges(),dg[0] if dg else 0, dg.count(3)))
        if FF<=2 and kind in ("E6","E8","A"): print(kind,n,"FF",FF,"dis",sorted(sh),"nsec",len(sec))
