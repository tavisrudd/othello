"""Private C1484 exhaustive and exact-integer replay. No external packages."""
import argparse
import importlib.util
import json
from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
from itertools import combinations_with_replacement, product
from math import gcd, isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
LAT = HERE.parent / 'lattice-replay'
PACKET = HERE.parent / 'replay' / 'paired.json'
OUT = HERE / 'packing.json'


def require(cond, *context):
    if not cond:
        raise ValueError(context)


def pinned(path, digest):
    data = path.read_bytes()
    require(sha256(data).hexdigest() == digest, 'pin', path)
    return data


pinned(LAT/'check.py', 'e388ee986af3f136cadbb416f5ce7c452cb9f6b61e8473ad07dd3c0de4fac7e0')
spec = importlib.util.spec_from_file_location('lattice', LAT/'check.py')
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)


def cap(d, r, j, q):
    m = d-r
    if not m:
        return j//r
    a, h = divmod(max(0, q-r*j), m*d)
    b = (isqrt(r*r+4*h)-r)//2
    b += b*(b+r) < h
    require(0 <= b <= m and b*(b+r) >= h and
            (not b or (b-1)*(b-1+r) < h), 'integer root')
    return (j-a*m-b)//r


def gain_limit(d):
    return (d-2+(d-1)**2//4)//d


def gain_check(d, r, delta):
    require(0 <= delta <= ((d-r)**2+4*d*r-1)//(4*d*r), 'ceiling', d,r,delta)
    if r == 1 and d >= 2:
        require(delta <= gain_limit(d), 'exact ceiling', d,delta)


def bracket(d, r, n, j, q):
    if not n:
        require(j == q == 0, 'empty')
        return (0,0),(0,0)
    lo, hi = old.round_in(old.sharp(d,r,n,j,q))
    top = min(hi, cap(d,r,j,q))
    low = max(lo, n-cap(d,d+1-r,d*n-j,d*d*n-2*d*j+q))
    require(0 <= lo <= low <= top <= hi <= n, 'interval', d,r,n,j,q)
    gain_check(d,r,hi-top)
    gain_check(d,d+1-r,low-lo)
    return (low,top),(lo,hi)


def small_exact(d, r, n, j, q):
    # All attainable counts on at most four sites via elimination.
    k = (q-j)//2
    z0 = max(0, (2*k-j+2)//3)
    z1 = min(n-j+k,k//3) if d == 3 else 0
    return {(j-k+z,k-2*z,z)[r-1] for z in range(z0,z1+1)}


def possible(d,r,n,j,q,k,whole):
    """Independent fixed-count check by balancing or saturating each group."""
    if not (0 <= k <= n and k*r <= j <= d*k+(n-k)*(r-1)):
        return False

    def balance(m, total):
        if not m:
            return 0
        x,y = divmod(total,m)
        return (m-y)*x*x+y*(x+1)**2

    def saturate(m,total,a,b):
        if a == b:
            return m*a*a
        if not whole:
            # Endpoint mixture with prescribed mean.
            return (a+b)*total-m*a*b
        full, rem = divmod(total-a*m,b-a)
        return full*b*b+(m-full)*a*a+rem*(2*a+rem)

    # Any transfer out of the lower group into the upper group increases
    # the second moment. Use opposite ends of the feasible upper-group sum.
    s = max(k*r,j-(n-k)*(r-1))
    low = balance(k,s)+balance(n-k,j-s)
    s = min(d*k,j)
    high = saturate(k,s,r,d)+saturate(n-k,j-s,0,r-1)
    return low <= q <= high


def exhaustive():
    totals = Counter()
    witnesses = {}
    chain = sha256()
    for d in range(1,9):
        max_gain = -1
        for n in range(1,8):
            inputs = [(xs,sum(xs),sum(x*x for x in xs))
                      for xs in combinations_with_replacement(range(d+1),n)]
            totals['residual_multisets'] += len(inputs)
            for r in range(1,d+1):
                values = defaultdict(set)
                feasible = defaultdict(set)
                for xs,j,q in inputs:
                    k = sum(x >= r for x in xs)
                    values[j,k].add(q)
                    feasible[j,q].add(k)
                extrema = {key:(min(y),max(y)) for key,y in values.items()}
                for (j,q), exact in sorted(feasible.items()):
                    key = d,r,n,j,q
                    (a,b),(l,h) = bracket(*key)
                    accepted = set()
                    for k in range(n+1):
                        u,v = extrema.get((j,k),(1,0))
                        if u <= q <= v:
                            accepted.add(k)
                        require(possible(*key,k,True) == (u <= q <= v),
                                'fixed-k oracle',key,k)
                        require(possible(*key,k,False) == (l <= k <= h),
                                'real-mass count',key,k)
                    require(accepted == set(range(a,b+1)) and exact <= accepted,
                            'bracket',key,accepted,exact,a,b)
                    if d <= 3:
                        require(small_exact(*key) == exact,'small rule',key)
                        totals['exact_four_site_checks'] += 1
                    if d <= 5 and n <= 5:
                        require(old.extremes(*key) == old.sharp(*key),
                                'extreme supports',key)
                        totals['real_lp_checks'] += 1
                    if r == 1 and h-b > max_gain:
                        max_gain = h-b
                        witnesses[d] = [max_gain,n,j,q,h,b]
                    totals['records_cutoffs'] += 1
                    totals['candidate_counts'] += n+1
                    totals['upper_tightened'] += h>b
                    totals['lower_tightened'] += a>l
                    totals['bracket_has_unattained_count'] += exact != accepted
                    totals['bracket_endpoint_unattained'] += a not in exact or b not in exact
                    chain.update(bytes((*key[:-1],q//256,q%256,a,b,l,h,*sorted(exact),255)))
        if d >= 2:
            require(max_gain == gain_limit(d),'saturation',d,max_gain)
    return dict(totals=totals, r1_examples=witnesses, transcript=chain.hexdigest())


def normalize(row,t):
    n,j,q,x,y,g = row
    d = (y-x)//g
    r = (t-x+g-1)//g
    a,rem = divmod(j-x*n,g)
    b,rem2 = divmod(q-2*x*j+x*x*n,g*g)
    require(not rem and not rem2 and 1 <= r <= d,'normalization',row,t)
    return d,r,n-2,a-d,b-d*d


def cell(row,t,verify=False):
    n,j,q,x,y,g = row
    if t <= x or t > y:
        c = n if t <= x else 0
        return ((c,c),)*3
    key = normalize(row,t)
    d,r,m,u,v = key
    packed,rounded = bracket(*key)
    hybrid = packed
    if d <= 3:
        # Use endpoints only, never enumerate the large-count z range.
        k = (v-u)//2
        z0 = max(0,(2*k-u+2)//3)
        z1 = min(m-u+k,k//3) if d == 3 else 0
        tails = [(u-k+z,k-2*z,z)[r-1] for z in (z0,z1)]
        hybrid = min(tails),max(tails)
    if verify:
        for pair,whole in [(packed,True),(rounded,False)]:
            a,b = pair
            for k,want in [(a,True),(b,True),(a-1,False),(b+1,False)]:
                require(possible(*key,k,whole) == want,'boundary',key,k,whole)
        if m:
            old.check_contact(*key)
            old.check_contact(d,d+1-r,m,d*m-u,d*d*m-2*d*u+v)
    return tuple((a+1,b+1) for a,b in (rounded,packed,hybrid))


@cache
def intervals(xs):
    row = old.direct(xs)
    out = []
    for t in range(-1,9):
        pairs = cell(row,t)
        actual = sum(x>=t for x in xs)
        require(all(a <= actual <= b for a,b in pairs),'tail',xs,t)
        out.append(pairs)
    return out


def refinement():
    counts = Counter()
    # Enumerate every nonempty unordered pair of children by their sizes,
    # then lexicographic order for equally large children.
    sets = {n:list(combinations_with_replacement(range(8),n)) for n in range(1,7)}
    for n in range(2,8):
        for m in range(1,n//2+1):
            for a in sets[m]:
                for b in sets[n-m]:
                    if m == n-m and a>b:
                        continue
                    parent = tuple(sorted(a+b))
                    counts['splits'] += 1
                    ga,gb = old.direct(a)[5],old.direct(b)[5]
                    counts['nonconstant_unequal_grids'] += (ga>0 and gb>0 and ga!=gb)
                    counts['constant_child'] += not ga or not gb
                    for t,(p,x,y) in enumerate(zip(intervals(parent),intervals(a),intervals(b)),-1):
                        for (l,h),(i,j),(s,v) in zip(p,x,y):
                            require(l <= i+s <= j+v <= h,'refinement',a,b,t)
                        counts['split_cutoffs'] += 1
                        counts['strict_packing_refinement'] += p[1][1]-p[1][0] > (
                            x[1][1]-x[1][0]+y[1][1]-y[1][0])
    return counts


def aggregate(weights, scale, t, *, direct=False):
    rows,kids = old.stages(weights,scale)
    require(rows == old.reverse_subsets(weights,scale),'reverse subset check')
    total = 1 << len(weights)
    require(sum(c[0] for c in rows.values()) == total,'mass')
    require(sum(c[1] for c in rows.values()) == 0 and
            sum(c[2] for c in rows.values()) == total*sum(x*x for x in weights),
            'unconditional moments')
    scores = defaultdict(list)
    if direct:
        for signs in product((-1,1),repeat=len(weights)):
            key = sum(s*((2*w+scale)//(2*scale)) for s,w in zip(signs,weights))
            scores[key].append(sum(s*w for s,w in zip(signs,weights)))
        require(set(scores)==set(rows),'labels')
    base = {name:[0,0] for name in old.METHODS}
    results = [[0,0] for _ in range(3)]
    details = Counter()
    for key,row in sorted(rows.items()):
        pairs = cell(row,t,True)
        if direct:
            require(row == old.direct(scores[key]),'direct record')
            actual = sum(s>=t for s in scores[key])
            details['actual'] += actual
            details['ties'] += scores[key].count(t)
            require(all(a<=actual<=b for a,b in pairs),'direct counts')
        children = [cell(k,t,True) for k in kids[key]]
        for vals,(a,b),parts in zip(results,pairs,zip(*children)):
            vals[0] += a
            vals[1] += b
            require(a <= sum(x for x,y in parts) <= sum(y for x,y in parts) <= b,
                    'final split',key)
        controls = old.bounds(row,t)
        require(pairs[0]==controls['sharp_integer'],'old counts')
        for name,(a,b) in controls.items():
            base[name][0] += a
            base[name][1] += b
        if row[3] < t <= row[4]:
            details['ambiguous'] += 1
            details['upper_changed'] += pairs[0][1] > pairs[1][1]
            details['lower_changed'] += pairs[0][0] < pairs[1][0]
            details['small_rule_changed'] += pairs[1] != pairs[2]
    summary = {name:old.summarize(pair,total) for name,pair in base.items()}
    totals = {k:v for k,v in zip(('rounded','packed','hybrid'),results)}
    return dict(cells=len(rows), details=details, counts=totals, denominator=total,
                packed=old.summarize(results[1],total)),summary,rows


def packet():
    row = json.loads(pinned(PACKET,old.DIGEST))
    prev = json.loads(pinned(LAT/'bounds.json',
        '7beb0d6ad6a85b8b58c068b2536b950cacff9959ad02914720e465370b320eff'))
    ws,g,t = row['weights'],row['step'],row['threshold']
    require((len(ws),g,t)==(256,100000,34252743),'target')
    require(len(row['signs'])==256 and set(row['signs'])==set('+-') and
            sum(w if s=='+' else -w for w,s in zip(ws,row['signs']))==t,'cutoff')
    answer,base,rows = aggregate(ws,g,t)
    require(answer['cells']==2685 and answer['details']['ambiguous']==65,'fixture')
    require(json.loads(json.dumps(base)) == prev['packet']['methods'],'pinned controls')
    answer['old_method_names'] = sorted(base)
    answer['width_reduction_counts'] = sum(
        abs(x-y) for x,y in zip(answer['counts']['rounded'],answer['counts']['packed']))
    return answer


def examples():
    ws = [23]*6+[22,17,12]
    t = sum(ws)-2*22
    nine,base,rows = aggregate(ws,23,t,direct=True)
    require(t==145 and nine['details']['actual']==4 and nine['details']['ties']==1,
            'nine flips')
    require(nine['counts']['rounded']==[4,6] and nine['counts']['packed']==[4,4],
            'decision')
    require(normalize(rows[7],t)==(11,1,7,7,37),'one negative')
    require(old.upper(11,1,7,7,37)==old.F(47,11),'middle triangle')
    nine['at_one_percent'] = {k: ('reject' if 100*b<=512 else
        'do_not_reject' if 100*a>512 else 'undecided')
        for k,(a,b) in nine['counts'].items()}
    six,_,six_rows = aggregate(list(range(100,106)),100,413,direct=True)
    require(normalize(six_rows[4],413)==(5,4,4,10,30) and
            six["counts"]["rounded"]==[2,3] and six["counts"]["packed"]==[3,3] and
            six["details"]["ties"]==1 and six["details"]["actual"]==3 and
            six["packed"]["at_0035"]=="do_not_reject", "six-block control")
    key = 3,2,6,9,19
    exact = sorted(sum(x>=2 for x in xs) for xs in
                   combinations_with_replacement(range(4),6)
                   if sum(xs)==9 and sum(x*x for x in xs)==19)
    require(set(exact)=={3}==small_exact(*key) and bracket(*key)[0][0]==2,
            'unattainable count')
    return dict(nine=nine,six=six,four_site_residual=dict(
        key=key,bracket=bracket(*key)[0],attained=exact))


def families():
    chain = sha256()
    stats = Counter()
    for d in range(3,4097):
        p = (d-1)//2
        for mode in ('exact','odd'):
            if mode=='odd' and d%2==0:
                continue
            nonzero = (1,2,p+1) if mode=='exact' else (1,p+1)
            n,j,q = p+len(nonzero),sum(nonzero),sum(x*x for x in nonzero)
            key = d,1,n,j,q
            pair,base = bracket(*key)
            gain = base[1]-pair[1]
            require(pair[1]==len(nonzero) and gain==(
                    gain_limit(d) if mode=='exact' else (p-1)//2),
                    'family',mode,d,pair,base)
            require(possible(*key,pair[1],True) and
                    not possible(*key,pair[1]+1,True),'maximal integer',key)
            require(possible(*key,base[1],False) and
                    not possible(*key,base[1]+1,False),'maximal relaxed',key)
            stats[mode] += 1
            chain.update(f'{mode},{d},{pair},{base}\n'.encode('ascii'))
            if d<=17:
                step = 2*d+1
                weights = [step]*(p+1)+[step-x for x in nonzero]+[step-d]
                t = sum(weights)-2*(step-1)
                obs,_,rows = aggregate(weights,step,t,direct=True)
                require(normalize(rows[len(weights)-2],t)==key,'family scale',key)
                require(obs['details']['actual']==pair[1]+2,'family signs',key)
                stats['sign_replays'] += 1
    return dict(counts=stats, transcript=chain.hexdigest())


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--write',action='store_true')
    mode.add_argument('--check',action='store_true')
    args = parser.parse_args()
    data = dict(schema='packing-1', decimal_scale=10**15, examples=examples(),
                enumeration=exhaustive(), splits=refinement(), families=families(),
                packet=packet())
    blob = (json.dumps(data,sort_keys=True,separators=(',',':'))+'\n').encode('ascii')
    if args.write:
        OUT.write_bytes(blob)
    else:
        require(OUT.read_bytes()==blob,'certificate mismatch')
    print(sha256(blob).hexdigest(),len(blob),'bytes')
    print(data['enumeration']['totals'])
    print(data['splits'])
    print(data['packet']['details'],data['packet']['width_reduction_counts'])


if __name__ == '__main__':
    main()
