"""Verify explicit-formula inequalities from the PARI spectrum. See aa.org."""
from math import isqrt
from pathlib import Path
from hashlib import sha256
from flint import arb, ctx
import json,sys

ctx.prec=120
L=arb(2).log()
pi=arb.pi()
disc=1120*L+784*arb(11).log()+839*arb(29).log()
arch=disc-840*(arb.const_euler()+(8*pi).log())
assert arch+86*arb(29).log()+840*pi**2/(6*L)<4572
assert arch-14*pi>2200

def weight(N,q):
    if N<8:
        v=1-arb(N).log()/(3*L)
    elif 2**20<N<2**26:
        v=(3-abs(arb(N).log()/L-23))/6
    else:
        return arb(0)
    return 2*arb(q).log()*v/arb(N).sqrt()

def record(path):
    data=Path(path).read_bytes()
    score=cost=strip=arb(0)
    last=count=active=side=0
    for line in data.splitlines():
        q,a=map(int,line.split())
        assert last<q<=2**26 and abs(a)<=isqrt(4*q) and (a*pow(q,5,29)-1-pow(q,11,29))%29==0
        last=q
        active+=1
        possible=q%29==1 and (q+1-a)%841==0
        n=840 if possible else 28
        strip+=4*n*arb(q).log()/(q+1)
        side+=q>2**20
        if 2**20<q<=22000000 and not possible:
            count+=1
            score+=28*weight(q,q)
        else:
            cost+=n*weight(q,q)/28
    powers=arb(0)
    for q in range(3,8193,2):
        if any(q%i==0 for i in range(3,isqrt(q)+1,2)):
            continue
        N=q if q in (11,29) else q*q
        while N<=2**26:
            n=56 if q==11 else 1 if q==29 else 840 if N%29==1 else 28
            strip+=4*n*arb(q).log()/(N+1)
            powers+=840*weight(N,q)/28
            N*=q
    def low(x):
        return int(x.floor().unique_fmpz())
    return dict(stream=sha256(data).hexdigest(),active=active,side=side,required=count,
                selected_floor=low(score),missed_floor=low(cost),other_floor=low(powers),
                grh_floor=low(score-cost-powers),strip_ceiling=low(strip)+1)

if __name__=='__main__':
    out=json.dumps(record(sys.argv[1]),sort_keys=True)+'\n'
    if sys.argv[2:]==['--check']:
        assert out==Path(__file__).with_name('adaptive.json').read_text()
    else:
        print(out,end='')
