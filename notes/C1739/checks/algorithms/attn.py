import numpy as np, itertools, math
from scipy.optimize import linprog
from fractions import Fraction as F
# Fibonacci sphere directions (outer approx => infeasible verdicts are rigorous up to LP tol)
def dirs(n):
    i=np.arange(n)+.5; ph=np.arccos(1-2*i/n); th=np.pi*(1+5**.5)*i
    return np.c_[np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)]
Dv=dirs(600)
def best(keys,vals,mass,sub,U):
    us=np.linspace(-U,U,21); 
    def feas(tol):
        rows=[]
        for u in us:
            e=mass*np.exp(u*keys); A=(e[:,None]*vals).sum(0)/e.sum()
            eu=np.exp(u*keys[sub]); dv=vals[sub]-A
            rows.append((Dv@dv.T-tol)*eu)
        M=np.vstack(rows)*1.0
        r=linprog(np.zeros(len(sub)),A_ub=M,b_ub=np.zeros(len(M)),A_eq=np.ones((1,len(sub))),b_eq=[1],bounds=(0,None),method='highs')
        return r.status==0
    lo,hi=0,1.
    if not feas(hi): return 9
    for _ in range(26):
        m=(lo+hi)/2
        if feas(m): hi=m
        else: lo=m
    return hi
def game(name,scale,c,mlast,U,tol):
    keys=np.array([-1,1]*3+[0.]); vals=np.vstack([np.repeat(np.eye(3),2,0),[c]])*scale; mass=np.array([1.]*6+[mlast])
    ok5=[];b4=9
    for k in (4,5):
        for s in itertools.combinations(range(7),k):
            b=best(keys,vals,mass,list(s),U)
            if k==4: b4=min(b4,b)
            elif b<=tol*1.0005: ok5.append((s,round(b/tol,3)))
            elif b<tol*1.5: print(' near miss',s,b/tol)
    print(name,'best 4-subset /tol',b4/tol,'feasible 5-subsets',ok5)
game('unit',1/32,(20,-19,0),1,math.log(6/5),1/8000)
game('heavy',1/3,(2,-1,0),18,math.log(2),1/240)
# Bayes DP for random order
from functools import lru_cache
full=frozenset(range(6))
def fits(c): # ending c: zero coordinate pair z must be intact, omit either other pair
    return [frozenset(x for x in full if x//2!=o) for o in range(3) if o!=c]
@lru_cache(None)
def V(seen,ret):  # before special; ret retained
    rest=[x for x in full if x not in seen]; n=len(rest)+1
    tot=F(0)
    tot+=F(sum(any((f&seen)<=ret for f in fits(c)) for c in range(3)),3)
    for x in rest:
        s2=seen|{x}; cand=ret|{x}
        tot+= V(s2,cand) if len(cand)<=5 else max(V(s2,cand-{y}) for y in cand)
    return tot/n
print('random-order Bayes value',V(frozenset(),frozenset()))
