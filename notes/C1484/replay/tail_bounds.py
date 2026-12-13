import bisect
import json
import math
import random
from fractions import Fraction as Q


def summaries(weights, step):
    # Each value: count, sum of residuals, sum of squared residuals, min, max.
    dp = {0: (1,0,0,0,0)}
    radius = 0
    work = 0
    for w in weights:
        q = (w+step//2)//step
        r = w-step*q
        radius += abs(r)
        nxt = {}
        work += 2*len(dp)
        for s,(c,u,v,l,h) in dp.items():
            for sign in (-1,1):
                t = s+sign*q
                e = sign*r
                x = (c,u+e*c,v+2*e*u+e*e*c,l+e,h+e)
                if t in nxt:
                    a,b,f,g,k = nxt[t]
                    x = (a+x[0],b+x[1],f+x[2],min(g,x[3]),max(k,x[4]))
                nxt[t] = x
        dp = nxt
    assert sum(x[0] for x in dp.values()) == 1 << len(weights)
    return dp, radius, work


def bounds(weights, step, threshold):
    dp, radius, work = summaries(weights,step)
    total = 1 << len(weights)
    glob_lo=glob_hi=ext_lo=ext_hi=0
    lo=hi=Q(0)
    ambiguous=0
    for s,(c,u,v,l,h) in dp.items():
        t = threshold-step*s
        glob_lo += c*(t<=-radius)
        glob_hi += c*(t<=radius)
        if t<=l:
            ext_lo+=c; ext_hi+=c; lo+=c; hi+=c
        elif t<=h:
            ext_hi+=c; ambiguous+=1
            mu=Q(u,c)
            var=Q(v,c)-mu*mu
            assert var>=0
            lower=Q(0); upper=Q(1)
            if mu>t-1:
                lower=1-var/(var+(mu-(t-1))**2)
            if t>mu:
                upper=var/(var+(t-mu)**2)
            assert lower<=upper
            lo+=c*lower; hi+=c*upper
    result = [(Q(glob_lo,total),Q(glob_hi,total)),(Q(ext_lo,total),Q(ext_hi,total)),(lo/total,hi/total)]
    assert result[0][0]<=result[1][0]<=result[2][0]<=result[2][1]<=result[1][1]<=result[0][1]
    return result,dict(states=len(dp),transitions=work,ambiguous_bins=ambiguous,dense_integer_width=2*sum(map(abs,weights))+1)


def exact_tail(weights, threshold):
    def sums(ws):
        a=[0]
        for w in ws:
            a=[s+w for s in a]+[s-w for s in a]
        return a
    n=len(weights)//2
    a=sums(weights[:n]); b=sorted(sums(weights[n:]))
    return Q(sum(len(b)-bisect.bisect_left(b,threshold-x) for x in a),1<<len(weights))


def main():
    rng=random.Random(20261208)
    trials=0
    for n in (12,20,28,32):
        for _ in range(6):
            w=[rng.randint(-1000000,1000000) for _ in range(n)]
            t=int(rng.uniform(-2,2)*math.sqrt(sum(x*x for x in w)))
            exact=exact_tail(w,t)
            for g in (10000,100000,500000):
                b,_=bounds(w,g,t)
                assert all(l<=exact<=h for l,h in b)
                trials+=1
    cases=[]
    for name,jitter in [('clustered',1000),('moderate',25000),('unstructured',50000)]:
        w=[rng.randint(1,20)*100000+rng.randint(-jitter,jitter) for _ in range(256)]
        t=round(1.8*math.sqrt(sum(x*x for x in w)))
        for step in (100000,20000,10000):
            b,metrics=bounds(w,step,t)
            row=dict(case=name,step=step,threshold=t,**metrics,**{k:[float(l),float(h)] for k,(l,h) in zip(('global','envelopes','moments'),b)})
            cases.append(row)
    print(json.dumps(dict(exact_validation_cases=trials,large_cases=cases),indent=2))

if __name__=='__main__':
    main()
