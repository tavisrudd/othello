import sys,json
from pathlib import Path
sys.path.insert(0,'verification')
import verify_release as v
pr=Path('.').resolve(); rr=pr.parent.parent
I=json.loads((pr/'verification/statement_identity.json').read_text());M=json.loads((pr/'verification/trust_manifest.json').read_text())
new=v.build_fingerprint(rr,pr,M,I);old=json.loads((pr/v.FINGERPRINT).read_text())
def d(a,b,p=''):
    if type(a)!=type(b): print(p,str(a)[:80],str(b)[:80]);return
    if isinstance(a,dict):
        for k in sorted(set(a)|set(b)): d(a.get(k),b.get(k),p+'/'+k)
    elif a!=b: print(p,str(a)[:150],'->',str(b)[:150])
d(old,new)
