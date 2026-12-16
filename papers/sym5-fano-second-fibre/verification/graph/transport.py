"""Apply the two signed graph measurements, compare the full line with PARI."""
import json, sys, subprocess
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0,str(Path(__file__).resolve().parent))
import verify as v

def transport(pari=False):
    data=json.loads(Path(__file__).with_name('rows.json').read_text())
    p,ell=257,89
    assert (data['p'],data['ell'],data['order'])==(p,ell,267)
    root,q=v.curve(4,p)
    target=(-3024%p,-26136%p)
    assert list(root)==data['root'] and q==(146,209)
    assert len(v.points(*root,p))==len(v.points(*target,p))==266
    G=next(P for P in v.points(*root,p) if v.mul(ell,P,root[0],p) is None)
    assert list(G)==data['generator']
    t=3*(4-5)*(4+27)%p
    def image(i):
        P=v.mul(i,G,root[0],p)
        Q=v.velu(P,*root,t,p)
        assert v.on_curve(Q,*q,p)
        T=v.scale(v.mul(9,Q,q[0],p),96,p)
        assert v.on_curve(T,*target,p)
        return T
    mapped=[image(i) for i in range(ell)]
    assert len(set(mapped))==ell and mapped[0] is None
    assert all(T == v.mul(i,mapped[1],target[0],p) for i,T in enumerate(mapped))
    if pari:
        cmd=f"""p=257;E=ellinit([Mod(52,p),Mod(172,p)]);F=ellinit([Mod(146,p),Mod(209,p)]);
    H=[Mod({G[0]},p),Mod({G[1]},p)];f=ellisogeny(E,x-Mod({t},p))[2];
    for(i=1,88,P=ellmul(E,H,i);Q=ellmul(F,ellisogenyapply(f,P),9);print(lift([Q[1]/Mod(96,p)^2,Q[2]/Mod(96,p)^3])));
    """
        res=subprocess.run(['gp','-fq'],text=True,input=cmd,capture_output=True,check=True)
        assert not res.stderr,res.stderr
        assert [tuple(json.loads(r)) for r in res.stdout.splitlines()]==mapped[1:]
    assert len(data['rows'])==4
    raw=[]
    for j,row in enumerate(data['rows']):
        g,i,n=[([0,1,3,2,5,4],2,69495),([1,2,0,5,3,4],0,63552)][j%2]
        assert (row['marking'],row['permutation'],row['edge'],row['count'])==((2,-2)[j//2],g,i,n)
        assert sum(int(k)*a for k,a in row['closed_points'].items())==n
        assert row['chord_checks']>0 and row['log']==row['logs'][i]
        raw.append(row['log'])
    assert sum(raw)%ell==data['total']
    assert (5*p*p+6*p+5)%ell==0
    signed=[(-8*sum(raw[i:i+2]))%ell for i in (0,2)]
    half=sum(signed)*pow(2,-1,ell)%ell
    T=mapped[half]
    assert v.mul(ell,T,target[0],p) is None
    return dict(raw=raw,root_logs=signed,mean_log=half,root_generator=G,
                target_generator=mapped[1],target=T,order=ell if T else 1)
if __name__=='__main__':
    if not __debug__: raise RuntimeError('assertions required')
    print(json.dumps(transport("--pari" in sys.argv),sort_keys=True,indent=2))
