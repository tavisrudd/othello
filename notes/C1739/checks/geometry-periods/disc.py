import json,glob
for f in glob.glob('/home/tavis/.codex/sessions/2026/12/12/*.jsonl'):
    t=open(f,errors='ignore').read()
    if 'Use the approved formal-proof disclosure' not in t: continue
    print(f.split('/')[-1])
    for l in t.splitlines():
        try:d=json.loads(l)
        except:continue
        p=d.get('payload') or {}
        if isinstance(p,dict) and p.get('type')=='message' and p.get('role')=='user' and '2026-12-12T20:30'<d.get('timestamp','')<'2026-12-12T21:24':
            print(d['timestamp'],json.dumps(p.get('content'))[:700])
