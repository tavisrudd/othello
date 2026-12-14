"""Run inside notes/C1555/twists with PARI/GP on PATH."""
import csv, io, itertools, math, pathlib, subprocess, sys

def output(name, data):
    path = pathlib.Path(name)
    if sys.argv[1:] == ['--check']:
        if path.read_bytes() != data.encode('ascii'):
            raise ValueError(name)
    elif sys.argv[1:] == ['--write']:
        path.write_bytes(data.encode('ascii'))
    else:
        raise ValueError('choose --check or --write')

run = subprocess.run(['gp', '-fq', 'screen.gp'], capture_output=True, text=True, check=True)
if run.stderr:
    raise ValueError(run.stderr)
stream, local = run.stdout.split('LOCAL\n')
reader = csv.reader(io.StringIO(stream))
assert next(reader) == ['d','N5','sign','k29','k89']
twists = {d:(n,w,a,b) for d,n,w,a,b in (map(int,row) for row in reader)}
def fundamental(d):
    k = d//4 if d%4==0 else d
    return (d%4==1 or (d%4==0 and k%4 in (2,3))) and all(k%(i*i) for i in range(2,math.isqrt(abs(k))+1))
assert list(twists)==[d for d in range(-512,513) if d!=1 and d%89 and fundamental(d)]
for d,(n,w,a,b) in twists.items():
    for p,r in [(29,a),(89,b)]:
        assert pow(d,(p-1)//2,p)==r%p
output('twists.csv',stream)
rows = []
for i,j in itertools.combinations(sorted((d for d in twists if d<0),reverse=True),2):
    # The squarefree kernels of i,j multiply modulo squares.
    r=i*j//math.gcd(i,j)**2
    while r%4==0:
        r//=4
    if r%4!=1:
        r*=4
    if r not in twists:
        continue
    ds=(r,i,j)
    ns,ws,m,l=zip(*(twists[d] for d in ds))
    if min(ws)<0:
        continue
    assert l[0]==l[1]*l[2]
    if all(m):
        assert m[0]==m[1]*m[2]
    cost=[math.isqrt(n*10**24) for n in ns]
    rows.append((max(ns),sum(cost),ds,ns,m,l))
def ratio(s):
    unit=math.isqrt(317499070821433344*10**24)
    z=(s*1000000+unit//2)//unit
    return f'{z//1000000}.{z%1000000:06d}'
out=io.StringIO()
writer=csv.writer(out,lineterminator='\n')
writer.writerow('worst_rank total_rank real im1 im2 Nreal Nim1 Nim2 real29 im129 im229 real89 im189 im289 worst_ratio total_ratio'.split())
tr={t[2]:k for k,t in enumerate(sorted(rows,key=lambda t:(t[1],t[0],t[2])),1)}
for k,(mx,s,ds,ns,m,l) in enumerate(sorted(rows),1):
    writer.writerow([k,tr[ds],*ds,*ns,*m,*l,ratio(math.isqrt(mx*10**24)),ratio(s)])
output('fields.csv',out.getvalue())
print('twists, coprime, fields',len(twists),sum(math.gcd(d,174)==1 for d in twists),len(rows))
assert rows and sorted(rows)[0][2]==(24,-3,-8)
assert tr[24,-3,-8]==1
assert all(r[4][0]==1 for r in rows)
assert all(abs(r[1]-s[1])>3 or sorted(r[3])==sorted(s[3]) for r,s in itertools.combinations(rows,2))
lines=local.splitlines(keepends=True)
assert len(lines)==45
for i,d in enumerate([24,-3,-8,-87,-232]):
    block=lines[9*i:9*i+9]
    n,w,a,b=twists[d]
    assert block[:5]==[f'd {d}\n','m 5\n',f'conductor {n}\n','root_number 1\n','gamma -2,-1,-1,0,0,1\n']
    assert block[7]=='bad 29 '+{0:'1',-1:'1,1',1:'1,-1'}[a]+'\n'
    output(f'd{d}.local',''.join(block[1:]))
