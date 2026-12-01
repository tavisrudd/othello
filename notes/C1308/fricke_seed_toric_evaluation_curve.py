"""Construct the quotient of the tame markings on which the node functions can be evaluated."""

import argparse
from collections import Counter, deque
from itertools import combinations, permutations
import json
from pathlib import Path

from fricke_seed_toric_dyadic import (act_on_line, checkerboard_pairs, marked_type_action,
                                      projective_lines, reduce_line, transverse)
from fricke_seed_toric_type import action

HERE = Path(__file__).resolve().parent
S, U, T = (0,-1,1,0), (0,-1,1,-1), (1,1,0,1)


def sign_labels(pairs, blocks):
    lookup = {tuple(pair):(block, sign) for block,entries in enumerate(blocks)
              for row,sign in entries for pair in [pairs[row]]}
    labels = {}
    for v,w in permutations(projective_lines(16),2):
        if not transverse(v,w):
            continue
        a,b = reduce_line(v), reduce_line(w)
        orientation = 1
        if (a,b) not in lookup:
            a,b = b,a
            orientation = -1
        block,sign = lookup[a,b]
        labels[v,w] = (block, orientation * sign * (-1)**((v!=reduce_line(v))+(w!=reduce_line(w))))
    assert len(labels)==384 and set(Counter(labels.values()).values()) == {16}
    return labels


def curve_profile(markings, movements):
    indices = {m:i for i,m in enumerate(markings)}
    perms = {name:[indices[move(m)] for m in markings] for name,move in movements.items()}
    size = len(markings)
    assert all(len(set(p))==size for p in perms.values())
    orbit = {0}
    queue = deque([0])
    while queue:
        i = queue.popleft()
        for generator in ('S','U'):
            j = perms[generator][i]
            if j not in orbit:
                orbit.add(j)
                queue.append(j)
    assert len(orbit)==size
    e2 = sum(i==j for i,j in enumerate(perms['S']))
    e3 = sum(i==j for i,j in enumerate(perms['U']))
    assert all(perms['S'][perms['S'][i]]==i and perms['U'][perms['U'][perms['U'][i]]]==i for i in range(size))
    seen = set()
    widths = Counter()
    for i in range(size):
        if i in seen:
            continue
        j, width = i,0
        while j not in seen:
            seen.add(j)
            width += 1
            j=perms['T'][j]
        assert i==j
        widths[width]+=1
    twelve_g = 12+size-3*e2-4*e3-6*sum(widths.values())
    assert twelve_g % 12 == 0
    return {'index':size, 'order_two_elliptic_points':e2, 'order_three_elliptic_points':e3,
            'cusps':sum(widths.values()),'width_counts':dict(sorted(widths.items())), 'genus':twelve_g//12}


def compute():
    blocks = json.loads((HERE/'fricke_seed_toric_dyadic.json').read_bytes())['projector_signed_blocks']
    pairs = checkerboard_pairs()
    labels = sign_labels(pairs,blocks)
    primeside = list(combinations(range(48),2))
    full = [(b,p,e) for b in range(12) for p in primeside for e in (-1,1)]
    actions = {}
    dyadic = {}
    unsigned = {}
    for tag,g in [('S', S),('U', U),('T', T)]:
        moves = marked_type_action(g,pairs,blocks)
        for (v,w),(b,e) in labels.items():
            d,f = moves[b]
            assert labels[act_on_line(g,v),act_on_line(g,w)] == (d,e*f)
        def move(mark,moves=moves,g=g):
            b,(a,c),e = mark
            d,f = moves[b]
            x,y = action(g,a), action(g,c)
            return d,tuple(sorted((x,y))), e*f*(1 if x<y else -1)
        actions[tag] = move
        dyadic[tag] = lambda m,moves=moves: (moves[m[0]][0],m[1]*moves[m[0]][1])
        unsigned[tag] = lambda m,moves=moves: moves[m][0]
    profile = curve_profile(full,actions)
    assert profile['index']*32==866304
    return {'degree_from_normalization':32,'full_quotient':profile,
            'dyadic_signed':curve_profile([(b,e) for b in range(12) for e in (-1,1)],dyadic),
            'dyadic_unsigned':curve_profile(list(range(12)),unsigned)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    raw=(json.dumps(compute(),sort_keys=True,indent=2)+'\n').encode()
    path=Path(__file__).with_suffix('.json')
    if args.check:
        if raw != path.read_bytes():
            raise ValueError('Evaluation curve differs from replay')
        print('Evaluation curve verified')
    else:
        path.write_bytes(raw)


if __name__=='__main__':
    main()
