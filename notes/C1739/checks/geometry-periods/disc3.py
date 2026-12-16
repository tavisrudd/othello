import json
f='/home/tavis/.codex/sessions/2026/12/09/rollout-2026-12-09T10-41-39-01a25be5-8ad8-7e70-b25c-a80621e6ec29.jsonl'
for l in open(f):
    try:d=json.loads(l)
    except:continue
    ts=d.get('timestamp','')
    if not '2026-12-12T20:55'<ts<'2026-12-12T21:25': continue
    p=d.get('payload') or {};s=json.dumps(p)
    if p.get('type')=='message' and p.get('role') in('user','assistant'): print(ts,p['role'],s[60:900])
    elif 'approved formal-proof disclosure' in s or ('isclosure' in s and 'call' in str(p.get('type'))): 
        i=s.find('isclosure');print(ts,p.get('type'),s[max(0,i-300):i+300])
