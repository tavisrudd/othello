"""Independent rooted-branch dynamic program for canonical radius-two profiles."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement, product
import json
import lzma
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
PROFILES = {(1,(3,1,1)):1, (1,(2,2,1)):2, (2,(3,1)):4, (2,(2,2)):8, (3,(3,)):16}


def score_edge(r, b):
    return r*(4-r) + b*(6-b)


def profile(residents, neighbours):
    occupied = tuple(sorted((x for x in neighbours if x), reverse=True))
    return PROFILES.get((residents, occupied), 0)


def value(score, demands):
    return (score, -demands.count(6), -demands.count(5), -demands.count(4))


@cache
def branch(arm, h, length):
    total = sum(arm)
    choices = {}
    for red in product(*(range(n + 1) for n in arm)):
        r = sum(red)
        if r > 4 or total-r > 6:
            continue
        b = tuple(n-x for n,x in zip(arm,red))
        demands = []
        if b[0]:
            demands.append(b[0] + int(total-r < 6) + int(b[1]>0) + int(b[2]>0))
        demands.extend(x + int(x<6) for x in b[1:] if x)
        score = h*score_edge(r,total-r) + length*sum(score_edge(red[i],b[i]) for i in (1,2))
        offer = value(score,demands)
        flag = profile(b[0], (6-total+r, b[1], b[2]))
        for pins in b[1:]:
            flag |= profile(pins, (6-pins,))
        if r not in choices or offer > choices[r][0]:
            choices[r] = offer, flag
        elif offer == choices[r][0]:
            choices[r] = offer, choices[r][1] | flag
    return choices


def winning_masks(hub, arms, h=1, length=1):
    sizes = tuple(map(sum,arms))
    best = None
    mask = any_mask = 0
    for groups in product(*(branch(a,h,length).items() for a in arms)):
        red = tuple(r for r,_ in groups)
        resident_free = 4-sum(red)
        if not 0<=resident_free<=hub:
            continue
        resident = hub-resident_free
        blue = tuple(n-r for n,r in zip(sizes,red))
        occupied = tuple(sorted((x for x in blue if x),reverse=True))
        root_demand = [resident+len(occupied)] if resident else []
        score = tuple(map(sum, zip(value(0,root_demand), *(v for _,(v,_) in groups))))
        flag = PROFILES.get((resident,occupied),0)
        anywhere = flag
        for _,(_,below) in groups:
            anywhere |= below
        if best is None or score>best:
            best,mask,any_mask = score,flag,anywhere
        elif score==best:
            mask |= flag
            any_mask |= anywhere
    return mask,any_mask


def key(counts):
    return counts[0],tuple(sorted((counts[1+i],*sorted(counts[4+2*i:6+2*i])) for i in range(3)))


def scan():
    arms = [(a,b,c) for a in range(5) for b in range(5) for c in range(b,5) if a+b+c<=10]
    seen = {}
    for triple in combinations_with_replacement(arms,3):
        hub = 10-sum(map(sum,triple))
        if 0<=hub<=4:
            m = winning_masks(hub,triple)
            if m[1]:
                seen[(hub,triple)] = m
    return seen


def main():
    expected = scan()
    if len(sys.argv)>1:
        with lzma.open(sys.argv[1], 'rt') as src:
            actual = json.load(src)['cases']
        recorded = {key(c['counts']):(c['profile_mask'],c['any_mask']) for c in actual}
        if recorded!=expected or len(recorded)!=len(actual):
            raise ValueError('independent profile-domain mismatch')
    h=Counter(m for m,_ in expected.values() if m)
    a=Counter(m for _,m in expected.values())
    report=dict(orbit_count=len(expected),root_masks=dict(sorted(h.items())),any_masks=dict(sorted(a.items())))
    if len(sys.argv)>1:
        details={}
        for i,name in enumerate("ABCDE"):
            bit=1<<i
            root=[c for c in actual if c['profile_mask']&bit]
            anywhere=[c for c in actual if c['any_mask']&bit]
            first=min(root,key=lambda c:(c['diameter'],max(map(len,c['vertices'])),c['counts']))
            details[name]=dict(root_orbits=len(root),root_labelled=sum(c['orbit'] for c in root),
                any_orbits=len(anywhere),any_labelled=sum(c['orbit'] for c in anywhere),
                min_diameter=first['diameter'],root_depth=max(map(len,first['vertices'])),counts=first['counts'])
        report['profiles']=details
        report['all_labelled']=sum(c['orbit'] for c in actual)
        report['diameter_orbits']=dict(sorted(Counter(c['diameter'] for c in actual).items()))
        report['short_rank_orbits']=dict(sorted(Counter(c['stage_ranks'][-1] for c in actual).items()))
    print(json.dumps(report,sort_keys=True))


if __name__=='__main__':
    main()
