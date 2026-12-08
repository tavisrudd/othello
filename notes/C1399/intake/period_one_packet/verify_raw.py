#!/usr/bin/env python3
from verify_local import *
def raw_row(q):
    r=mat(q,17);ids=r['row_indices'];k=[r['graph_factor']*a%17 for a in r['shuffle_coefficients']]
    def central(h):return (int(h==I)-(1+5*(sum(h[i]==i for i in range(6))-1))*pow(60,-1,17))%17
    reps=[tuple(map(int,x)) for x in ['013254','024153','045231','120534']]
    def data(rs):
        u,v,a,b,w=rs;raw={I:[0]*5}
        for g,log in zip(reps,[[u,u,v,v,0,0],[a,0,0,0,0,0],[b,0,0,0,0,0],[w,w,w,0,0,0]]):
            for h in G:
                t=comp(comp(h,g),inverse(h));H=inverse(h);L=[(log[H[i]]-log[H[5]])%17 for i in range(5)]
                assert t not in raw or raw[t]==L
                raw[t]=L
        assert len(raw)==60
        return [sum(central(comp(inverse(G[idx//5]),h))*raw[h][idx%5] for h in G)%17 for idx in ids]
    raw=[sum(a*b for a,b in zip(k,data([int(i==j) for i in range(5)])))%17 for j in range(5)]
    return {'q':q,'weighted_coefficients':k,'raw_coefficients':raw}
if __name__=='__main__':
    R=[raw_row(q) for q in [9,13]];assert R[1]['raw_coefficients']==[0,1,14,3,10]
    print('PASS conjugacy expansion:',R)
    (OUT/'raw.json').write_text(json.dumps(R,indent=2)+'\n')
