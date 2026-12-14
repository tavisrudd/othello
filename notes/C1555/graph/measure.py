"""Two prescribed class sums on the second fibre. Run with Sage Python."""
from pathlib import Path
import json, sys, multiprocessing, os
from runpy import run_path
sys.dont_write_bytecode = True
repo = Path(__file__).resolve().parents[3]
paper = repo / "papers/sym5-fano-selmer/verification"
native = repo / "notes/C1331/k1-native"
sys.path[:0]=[str(native),str(paper)]
from sage.all import GF, EllipticCurve, matrix
import adapter, k1_fixed_class as k1, twist_fixed_lines as twist
from pair_trace import make_incidence_sum
from trace import elliptic_traces,root_coefficients

p,ell=257,89
targets=[((0,1,3,2,5,4),2),((1,2,0,5,3,4),0)]
def measure(arg):
    marking,index=arg
    s=field(marking)
    g,i=targets[index]
    count=dict(fast=0,fallback=0,verified=0)
    original=twist.incidence_sum
    chord=k1.edge_image
    fast=make_incidence_sum(original,count,False)
    def doubled(*args):
        v=fast(*args)
        return None if v is None else 2*v
    twist.incidence_sum=doubled
    k1.edge_image=lambda *args:2*chord(*args)
    try:
        row=k1.fixed_class(g,p,s,1,triples,curve,logs,
                lambda coeffs:adapter.rational_lines(coeffs,p,sys.argv[1]))
    finally:
        twist.incidence_sum=original
        k1.edge_image=chord
    assert sum(int(d)*int(n) for d,n in row['closed_points'].items())==row['count']
    row.update(marking=marking,edge=i,log=row['logs'][i],incidence=count)
    print(marking,index,row['count'],row['log'],file=sys.stderr,flush=True)
    return row

if __name__=='__main__':
    assert __debug__
    field=GF(p)
    z=field(261)
    ab=root_coefficients(p,int(z))
    assert ab==tuple(map(int,twist.coefficients(z)[0]))
    a=elliptic_traces(sys.argv[2],p,{'root':ab})['root']
    curve=EllipticCurve(field,ab)
    assert a==-9 and curve.cardinality()==p+1-a==267
    gen=min((v for v in curve.points() if v.order()==ell),key=lambda v:tuple(map(int,v.xy())))
    # 3 kills the other primary component and the inputs are doubled.
    logs={tuple(map(int,v)):int((pow(6,-1,ell)*i)%ell)
          for i in range(ell) for v in [i*gen]}
    logs={tuple(map(int,v)):logs[tuple(map(int,3*v))] for v in curve.points()}
    twist.fixed_lines.PRIME=p
    pencil=run_path(str(paper/'elliptic-factor.py'))
    original,triples=pencil['cubic_identity']()
    for s in (field(2),field(-2)):
        assert s*s==z
        pencil['check_smooth'](original,field,6/(s-1))
    print('validated',ab,gen,file=sys.stderr,flush=True)
    with multiprocessing.get_context('fork').Pool(4) as pool:
        rows=pool.map(measure,[(m,i) for m in (2,-2) for i in (0,1)])
    total=sum(r['log'] for r in rows)%ell
    print(json.dumps(dict(p=p,ell=ell,root=list(ab),generator=list(map(int,gen.xy())),
          order=267,rows=rows,total=total),indent=2,sort_keys=True))
