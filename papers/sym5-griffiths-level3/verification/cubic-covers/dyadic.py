from rank_bounds import *

def modalpha(x,N):return tuple(int(v)% (2**max(0,(N-i+2)//3)) for i,v in enumerate(x))
def reps(N):
    return product(*(range(2**max(0,(N-i+2)//3)) for i in range(3)))
def units(N):return (u for u in reps(N) if u[0]%2)
SQUARES={modalpha(mul(u,u),7) for u in units(7)}
assert len(SQUARES)==4
# equivalence of units by multiplication by square modulo alpha^7

def unitclass(u):return min(modalpha(mul(u,s),7) for s in SQUARES)
assert len({unitclass(u) for u in units(7)})==16

def dc(x):
    v,u=valunit(x,a);return (v%2,unitclass(u))
def local(A,B,N=13):
    av,au=valunit(A,a);bv,bu=valunit(B,a)
    allowed={dc(I),dc(B)}
    # If u modulo alpha^N gives R divisible by alpha^(N-6), it is
    # conservative to retain the class; otherwise the 7 digits of the unit are known.
    for t in range(-6,bv+7):
        w=min(2*t,av+t,bv)
        c2=power(a,2*t-w);c1=mul(au,power(a,av+t-w));c0=mul(bu,power(a,bv-w))
        c2,c1,c0=(modalpha(c,N) for c in (c2,c1,c0))
        for u in units(N):
            cl=(t%2,unitclass(u))
            if cl in allowed:continue
            R=modalpha(add(add(mul(c2,mul(u,u)),mul(c1,u)),c0),N)
            if R==Z:allowed.add(cl);continue
            k,Ru=valunit(R,a)
            if k+7>N or ((t+w+k)%2==0 and modalpha(mul(u,Ru),7) in SQUARES):allowed.add(cl)
    return allowed

def main():
    data=json.loads(Path('results/rank_bounds.json').read_text());out={}
    g=(-8,-6,9);b0=sub((25,0,0),scale(mul(g,g),12))
    for name,d in [('1',I),('d',(-7,26,-8))]:
        A=scale(d,150);B=scale(mul(mul(d,d),b0),225)
        BB=sub(mul(A,A),scale(B,4));AA=scale(A,-2)
        out[name]={}
        for key,AA0,BB0 in [('E',A,B),('Eprime',AA,BB)]:
            old=data[name][key];gens={'-1':(-1,0,0),'unit':(-1,1,0),**{p[0]:p[3] for p in primes}}
            candidates=[]
            for bits in old['survivors']:
                x=I
                for b,gn in zip(bits,old['generators']):
                    if b:x=mul(x,gens[gn])
                candidates.append((bits,x))
            for N in [9]:
                allowed=local(AA0,BB0,N)
                survivors=[bits for bits,x in candidates if dc(x) in allowed]
                print(name,key,N,len(allowed),len(survivors),flush=True)
                out[name][key]={'N':N,'local_classes':[list(x) for x in sorted(allowed)],'survivors':survivors,'count':len(survivors)}
                if N>=11 and len(allowed)==2:break
    Path('results/dyadic.json').write_text(json.dumps(out,indent=2))
if __name__=='__main__':main()
