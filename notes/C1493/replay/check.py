"""Deterministic reference checks for C1493. Run with python3 -I -B."""
import argparse
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from math import lcm
from pathlib import Path
import random
import runpy
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
FILES = {
    'code/check_geometry.py': '51c49462979ddfdb051c2c8235d6d16f55d48c34d03d6566777ac9f1b9e2222e',
    'results/geometry.json': '08c11796684156219e3c4ba0141c3a80fcb764b8d61f678587493dcf00d3088b',
}
ARCHIVE = '306a93215efa5c25624117e458835c480131251214d9a85a85aeb349394bd431'


def check(cond, msg):
    if not cond:
        raise ValueError(msg)


def encode(value):
    return (json.dumps(value, sort_keys=True, separators=(',',':'))+'\n').encode('ascii')


class Draws(random.Random):
    def __init__(self):
        super().__init__(113)
        self.tape = []

    def randrange(self,start,stop=None,step=1):
        check(step==1, 'random step')
        value = super().randrange(start,stop,step)
        lo,hi = (0,start) if stop is None else (start,stop)
        self.tape.append((hi-lo,value-lo))
        return value


def source(archive):
    check(__debug__, 'packet uses assertions')
    for name,digest in FILES.items():
        data = (ROOT/Path(name).name).read_bytes()
        check(sha256(data).hexdigest()==digest,'source pin')
    if archive:
        check(sha256(archive.read_bytes()).hexdigest()==ARCHIVE, 'archive pin')
        with ZipFile(archive) as z:
            for name in FILES:
                check(z.read('statistical-structure-packet/'+name)==
                      (ROOT/Path(name).name).read_bytes(),'archive input')
    expected = json.loads((ROOT/'geometry.json').read_bytes())['lumpability']
    original = runpy.run_path(str(ROOT/'check_geometry.py'))
    rng = Draws()
    original['fisher_cases'](rng)  # required RNG prelude
    got = original['lump_cases'](rng)
    check(json.loads(encode(got))==expected,'packet replay')
    return expected,rng.tape


def new_inputs():
    rng = Draws()
    for _ in range(100):
        for stop,count in [(20,20),(11,60),(5,20)]:
            for _ in range(count):
                rng.randrange(stop)
    quotient = [[[2+rng.randrange(8) for _ in range(6)] for _ in range(6)]
                for _ in range(3)]
    matrices = []
    for event in quotient:
        rows = []
        for i in range(24):
            row = []
            for count in event[i//4]:
                draws = [rng.randrange(4) for _ in range(count)]
                row.extend(draws.count(h) for h in range(4))
            rows.append(row)
        matrices.append(rows)
    trials = [([rng.randrange(11) for _ in range(24)],
               [rng.randrange(3) for _ in range(20)]) for _ in range(50)]
    return matrices,quotient,trials,rng.tape


def project(v):
    return [sum(v[4*g:4*g+4]) for g in range(6)]


def apply(x,A):
    return [sum(v*w for v,w in zip(x,col)) for col in zip(*A)]


def diffs(A,B):
    return [[e,i,g,v-B[e][i//4][g]] for e,mat in enumerate(A)
            for i,row in enumerate(mat) for g,v in enumerate(project(row))
            if v!=B[e][i//4][g]]


def totals(A):
    return [sum(map(sum,rows)) for rows in zip(*A)]


def scale(A,D):
    s = totals(A)
    return [[[a*(D//s[i]) for a in row] for i,row in enumerate(event)]
            for event in A]


def word_test(A,B,trials,digest):
    checks = 0
    for initial,word in trials:
        x,y = initial,project(initial)
        check(sum(x)>0,'positive starting mass')
        for e in word:
            x,y = apply(x,A[e]),apply(y,B[e])
            check(project(x)==y and sum(y)>0,'exact prefix')
            digest.update(encode(y))
            checks += 1
    return checks


def rational(v):
    return str(F(v))


def two_steps(A,B,D):
    # Word 00, terminal indicator of block 1. Only block 0 has two row choices.
    alt = project(A[0][0])
    options = [B[0], [alt]+B[0][1:]]
    check(alt!=B[0][0], 'distinct rows')
    policies = []
    for u,v in product(range(2),repeat=2):
        terminal = apply(options[u][0],options[v])
        policies.append(F(terminal[1],sum(terminal)))
    low,high = min(policies),max(policies)
    # Independent centered recursion on all actual source rows, without
    # materializing quotient policies. Positive word probability is guaranteed.
    for bound,op in ((low,min),(high,max)):
        value = [int(g==1)*bound.denominator-bound.numerator for g in range(6)]
        for _ in range(2):
            pay = [sum(weight*value[i//4] for i,weight in enumerate(row))
                   for row in A[0]]
            value = [op(pay[4*g:4*g+4]) for g in range(6)]
        check(value[0]==0,'backward test')
    actual = []
    likelihoods = []
    for i in range(4):
        term = project(apply(A[0][i],A[0]))
        actual.append(F(term[1],sum(term)))
        likelihoods.append(F(sum(term),D**2))
    check(low <= min(actual) <= max(actual) <= high,'fixed hidden rows')
    threshold = F(4,27)
    check(low==min(actual) and max(actual)<threshold<high,'separation')
    return dict(threshold=str(threshold),policies=list(map(rational,policies)),lo=rational(low),hi=rational(high),
                actual=list(map(rational,actual)),likelihoods=list(map(rational,likelihoods)))


def run(archive):
    pkt,tape = source(archive)
    A,B,trials,tape2 = new_inputs()
    check(tape==tape2,'all random choices')
    check(not diffs(A,B),'all labelled sums')
    s = totals(B)
    check(totals(A)==[x for x in s for _ in range(4)],'source totals')
    D = lcm(*s)
    a,b = scale(A,D),scale(B,D)
    check(not diffs(a,b) and set(totals(a)+totals(b))=={D},'normalized rows')
    data = dict(schema='quotient-control-1',seed=113,packet=pkt,target=B,
                totals=s,common_denominator=D,
                draws=len(tape),tape_sha256=sha256(encode(tape)).hexdigest(),
                inputs_sha256=sha256(encode([A,B,trials])).hexdigest())
    for tag,x,y in [('integer',A,B),('stochastic',a,b)]:
        digest = sha256()
        count = word_test(x,y,trials,digest)
        check(count==1000,'prefix count')
        data[tag]=dict(prefixes=count,transcript=digest.hexdigest())
    src = next(j for j,x in enumerate(A[0][0]) if x)
    dst = (src+4)%24
    A[0][0][src] -= 1
    A[0][0][dst] += 1
    changed = diffs(A,B)
    check(changed==[[0,0,0,-1],[0,0,1,1]] and
          changed[0][:3]==pkt['perturbation_witness'],'changed entries')
    check(totals(A)==[x for x in s for _ in range(4)],'preserved totals')
    event = sum(B[0][0])
    baseline,after = B[0][0][1],project(A[0][0])[1]
    data.update(transfer=[src,dst],deltas=changed,event_mass=str(F(event,s[0])),
                joint_tv=str(F(1,s[0])),posterior_tv=str(F(1,event)),
                first_target=[str(F(x,event)) for x in (baseline,after)],
                second_target=two_steps(scale(A,D),b,D))
    return data


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--archive',type=Path)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check',action='store_true')
    mode.add_argument('--write',action='store_true')
    args=parser.parse_args()
    output=ROOT/'control.json'
    data=run(args.archive)
    blob=encode(data)
    if args.write:
        output.write_bytes(blob)
    else:
        check(output.read_bytes()==blob,'certificate mismatch')
    print(sha256(blob).hexdigest(),len(blob))
    for name in ['totals','transfer','event_mass','joint_tv','posterior_tv','first_target','second_target']:
        print(name,data[name])
