import json,glob,re
hits=[]
for f in glob.glob('/home/tavis/.codex/sessions/2026/12/1[12]/*.jsonl'):
    t=open(f,errors='ignore').read()
    if 'formal-proof disclosure' not in t and 'approved disclosure' not in t.lower(): continue
    for l in t.splitlines():
        if 'isclosure' not in l: continue
        try:d=json.loads(l)
        except:continue
        ts=d.get('timestamp','')
        if not '2026-12-12T17'<ts<'2026-12-12T21:30': continue
        p=d.get('payload') or {}
        s=json.dumps(p)
        if p.get('type')=='message' and p.get('role')=='user' and 'AGENTS.md instructions' not in s[:400]:
            i=s.find('isclosure'); print('USER',f[-45:-6],ts,s[max(0,i-300):i+300]); 
        elif 'git commit' in s and 'formal-proof disclosure' in s:
            print('COMMIT',f[-45:-6],ts)
