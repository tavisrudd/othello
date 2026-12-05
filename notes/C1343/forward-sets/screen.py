import json,re,sys
A=re.compile(r'numeric|computation|computing|compute|experiment|verif|evidence|example',re.I)
B=re.compile(r'height|regulator|L-function|L-series|derivative|leading',re.I)
seen=set()
for f in sys.argv[1:]:
    R=json.load(open(f)); sel=[r for r in R if A.search(r['title']+' '+r['abstract']) and B.search(r['title']+' '+r['abstract'])]
    print(f'## {f} total={len(R)} selected={len(sel)}')
    for r in sel:
        k=(r['title'] or '').lower()[:50]
        if k in seen: continue
        seen.add(k); print(' ',r['year'],'|',r['title'][:110])
