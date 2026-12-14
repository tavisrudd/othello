"""Independent coefficient controls. Never modifies a certificate."""
from pathlib import Path
from math import isqrt
import hashlib, json, subprocess, tempfile, os
if not __debug__: raise RuntimeError("assertions required")
os.chdir(Path(__file__).resolve().parent)
binary=Path(os.getenv("BIN",Path.home()/".cache/ergodis/target/ergodis-private/release/deps/ergodis_tools-ea85a802467d449a"))
def prime(n):
    return all(n%i for i in range(2,isqrt(n)+1))
def call(cmd,**kw):
    res=subprocess.run(cmd,check=True,capture_output=True,text=True,**kw)
    if res.stderr: raise ValueError(res.stderr[:500])
    return res.stdout
def coefficients(d,a,b,limit):
    # Cover a complete prefix plus one good prime near each decimal scale.
    samples=[next(i for i in range(n,n-10000,-1) if prime(i)) for n in (10000,100000,1000000,10000000,100000000,limit)]
    primes=[p for p in range(2,1001) if prime(p)]
    good=[p for p in primes if p not in (2,3,29)]+samples
    with tempfile.TemporaryDirectory() as t:
        path=Path(t)/'primes'
        path.write_text(''.join(f'{p}\n' for p in good))
        raw=call([binary,'symmetric-power-l','ap','--curve',f'0,0,0,{a},{b}','--primes',path,'--verify'])
    traces=dict(tuple(map(int,line.split())) for line in raw.splitlines())
    assert list(traces)==good
    gp=f"""E=ellinit([{a},{b}]);L=lfunsympow(E,5);
print(Vec(lfunan(L,1000)));
print(vector({len(samples)},j,ellap(E,{samples}[j])));
"""
    ref,points=map(json.loads,call(['gp','-fq'],input=gp).splitlines())
    assert [traces[p] for p in samples]==points
    vals=[1]*1001
    for p in primes:
        def coefficient(j):
            if not j:return 1
            if p==2:return 0
            if p==3:return 0 if d==-8 or j%2 else (-243)**(j//2)
            if p==29:return (1 if d==24 else -1)**j
            # Multiply the three reciprocal quadratic factors for exponents 1,3,5.
            t=traces[p]
            s=[2,t]
            for i in range(2,6):s.append(t*s[-1]-p*s[-2])
            c=[1]+[0]*j
            for k in (1,3,5):
                for i in range(1,j+1):
                    c[i]+=s[k]*p**((5-k)//2)*c[i-1]-(p**5*c[i-2] if i>1 else 0)
            return c[j]
        q,j=p,1
        while q<=1000:
            v=coefficient(j)
            for i in range(q,1001,q):
                if i%(p*q):vals[i]*=v
            q*=p
            j+=1
    assert vals[1:]==ref
    print(d,hashlib.sha256(str(ref).encode()).hexdigest(),list(zip(samples,points)))
for row in [(24,-84,-121,330000000),(-8,-756,3267,990000000),(-3,-336,968,2640000000)]:
    coefficients(*row)
