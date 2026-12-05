#!/usr/bin/env python3
"""Socket-free support-five geometry search, no lattice or native-rank claim.

Run: python3 notes/C1320/depth-profile-support.py --diameter 5
Canonical JSON goes to stdout. Order: decreasing multiplicity tuple compared
lexicographically, topology bridge/pendant/trivalent, diameter, edge lengths,
then multiplicities in support order. All four-leaf/fifth-internal embeddings
of these metric trees satisfy the same combinatorial tests. A negative gate
means only that the explicitly implemented imported tests did not apply.
Five-leaf hulls are excluded, as requested; they are not checked here.
"""
import argparse
import itertools
import json


def comps(total, n, lower=0, upper=10):
    if n == 1:
        if lower <= total <= upper:
            yield (total,)
        return
    for a in range(lower, min(upper, total)+1):
        for tail in comps(total-a, n-1, lower, upper):
            yield (a,)+tail


TOPOLOGIES = {
 'bridge': ([(0,4),(1,4),(4,6),(6,5),(2,5),(3,5)], [0,1,2,3,6]),
 'pendant': ([(0,6),(6,4),(1,4),(4,5),(2,5),(3,5)], [0,1,2,3,6]),
 'trivalent': ([(0,4),(1,4),(4,5),(2,5),(3,5)], [0,1,2,3,4])}


def metric(edges, lengths, support):
    adj = [[] for _ in range(7)]
    for (a,b), d in zip(edges,lengths):
        adj[a].append((b,d)); adj[b].append((a,d))
    ds, dirs = [], []
    for root in support:
        distances, directions = {root:0}, {root:-1}
        queue=[root]
        for a in queue:
            for b,d in adj[a]:
                if b not in distances:
                    distances[b]=distances[a]+d
                    directions[b]=b if a == root else directions[a]
                    queue.append(b)
        ds.append([distances[a] for a in support])
        dirs.append([directions[a] for a in support])
    return ds,dirs


def arms(h, colour, directions):
    result={}
    for j,n in enumerate(colour):
        if j != h and n:
            direction=directions[h][j]
            result[direction]=result.get(direction,0)+n
    return sorted(result.values(),reverse=True)


def median(a,b,c,ds):
    return ds[a][c] == ds[a][b]+ds[b][c]


def spare(red, counts, ds):
    occupied=[i for i,n in enumerate(red) if n]
    for h in occupied:
        if counts[h] <= red[h]:
            continue
        if red[h] == 3:   # three-plus-one with a spare resident pin
            return 'three-plus-one-spare'
        if red[h] != 2:
            continue
        others=[i for i in occupied if i != h]
        if len(others)==1 and red[others[0]]==2:
            return 'two-plus-two-spare'
        if len(others)==2 and all(red[i]==1 for i in others):
            a,b=others
            if median(h,a,b,ds) or median(h,b,a,ds):
                return 'singleton-median-spare'
    return None


def classify(counts,ds,directions):
    # A fourfold-hub theorem independent of the selected free partition.
    for h,n in enumerate(counts):
        if n == 4:
            ext=list(counts); ext[h]=0
            if arms(h,ext,directions) in ([3,2,1],[2,2,2]):
                return None,'four-hub-balanced-arms'
    best=-1; opt=[]
    for red in comps(4,5,upper=4):
        if any(r>n for r,n in zip(red,counts)):
            continue
        blue=tuple(n-r for n,r in zip(counts,red))
        score=sum(ds[i][j]*(red[i]*red[j]+blue[i]*blue[j])
                  for i in range(5) for j in range(i+1,5))
        if score>best:
            best=score; opt=[(red,blue)]
        elif score==best:
            opt.append((red,blue))
    for red,blue in opt:
        gate=spare(red,counts,ds)
        if gate:
            return None,gate
    def demand_vector(pair):
        red,blue=pair
        demands=[blue[h]+len(arms(h,blue,directions)) for h in range(5) if blue[h]]
        return tuple(demands.count(d) for d in (6,5,4))
    lex=min(map(demand_vector,opt))
    canonical=[pair for pair in opt if demand_vector(pair)==lex]
    profiles=[]
    for red,blue in canonical:
        for h,k in enumerate(blue):
            if not k:
                continue
            bs=arms(h,blue,directions)
            signature=(k,tuple(bs))
            names={(1,(3,1,1)):'A',(1,(2,2,1)):'B',
                   (2,(3,1)):'C',(2,(2,2)):'D',(3,(3,)):'E'}
            name=names.get(signature)
            if not name:
                continue
            # Explicit local necessary constraints on each actual rooted arm.
            dirs=set(directions[h][j] for j in range(5) if j!=h)
            valid=True
            for direction in dirs:
                b=sum(blue[j] for j in range(5) if directions[h][j]==direction)
                r=sum(red[j] for j in range(5) if directions[h][j]==direction)
                if r>b or (b<=1 and r):
                    valid=False
            if not valid:
                continue
            if name=='E' and counts[h]==4:
                outside=[j for j in range(5) if j!=h]
                # Gromov product minimum gives the common stem h; external
                # diameter from its endpoint is max depth minus that stem.
                stem=min((ds[h][i]+ds[h][j]-ds[i][j])//2
                         for i in outside for j in outside)
                radius=max(ds[h][i] for i in outside)-stem
                if stem>radius:
                    return None,'severe-E-order'
            profiles.append({'name':name,'hub_support_index':h,'red':red,'blue':blue})
    if not profiles:
        return None,'no-canonical-profile'
    return {'score':best,'demand_vector':lex,'profiles':profiles},'unsettled'


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--diameter',type=int,default=5)
    args=parser.parse_args()
    if not 1<=args.diameter<=5:
        parser.error('bounded implementation permits diameter 1..5 only')
    print(json.dumps(enumerate_geometry(args.diameter)[0],sort_keys=True,indent=2))


def enumerate_geometry(bound):
    counts_list=list(comps(10,5,lower=1,upper=4))
    gate_counts={}; geometry_count=0; checked=0; witnesses=[]
    for topology,(edges,support) in TOPOLOGIES.items():
        # Every edge is on a path between marked leaves, so this finite bound
        # includes every positive integral metric with diameter at most D.
        for lengths in itertools.product(range(1,bound+1),repeat=len(edges)):
            ds,directions=metric(edges,lengths,support)
            diameter=max(map(max,ds))
            if diameter>bound:
                continue
            geometry_count+=1
            for counts in counts_list:
                checked+=1
                result,gate=classify(counts,ds,directions)
                if diameter<=4 and result is not None:
                    # Previously accepted diameter-four coverage, not
                    # independently proved by this geometry-only script.
                    result,gate=None,'imported-diameter-at-most-four'
                key=f'{diameter}:{gate}'
                gate_counts[key]=gate_counts.get(key,0)+1
                if result is not None:
                    witnesses.append({'signature':sorted(counts,reverse=True),
                        'topology':topology,'diameter':diameter,'edges':edges,
                        'lengths':lengths,'support':support,'multiplicities':counts,
                        'distance_matrix':ds,**result})
    witnesses.sort(key=lambda w:(w['signature'],w['topology'],w['diameter'],w['lengths'],w['multiplicities']))
    # One minimal representative per (signature,topology,diameter); full counts
    # and gate histogram retain the bounded negative/domain information.
    representatives={}
    for w in witnesses:
        representatives.setdefault((tuple(w['signature']),w['topology'],w['diameter']),w)
    return {'schema':'c1320-depth-profile-support-v1',
      'scope':'five marked support vertices: four leaves plus one internal; all positive integral lengths through specified diameter; no integral lattice ranks',
      'maximum_diameter':bound,'geometry_count':geometry_count,
      'imported_coverage':'The accepted five-profile report proves generation through diameter four.',
      'checked_blocks':checked,'multiplicity_vectors':len(counts_list),
      'gate_histogram':gate_counts,'unsettled_blocks':len(witnesses),
      'minimum_unsettled_diameter':min((w['diameter'] for w in witnesses),default=None),
      'lexicographically_first':witnesses[0] if witnesses else None,
      'representatives':list(representatives.values())},witnesses


if __name__=='__main__':
    main()
