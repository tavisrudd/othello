import json,glob,os,re
keys={'attention':'0dbb30d6a','multi':'ca4e1cdae','radial':'878984c19','trace':'22cfbb056','proj':'2711c8d72'}
out=[]
for f in sorted(glob.glob(os.path.expanduser('~/.codex/sessions/2026/12/13/*.jsonl'))):
    with open(f) as h:
        L=[next(h,None) for _ in range(40)]
    m=json.loads(L[0])['payload']; src=m.get('source')
    if not isinstance(src,dict) or 'subagent' not in src: continue
    sp=src['subagent'].get('thread_spawn',{})
    for l in L[1:]:
        if not l: continue
        r=json.loads(l); p=r['payload']
        s=json.dumps(p)
        if p.get('type') in('message','agent_message','inter_agent_communication') or 'role' in p:
            for k,c in keys.items():
                if c in s: out.append((k,os.path.basename(f)[19:27],sp.get('agent_path'),m.get('forked_from_id') is not None,s[:0], re.sub(r'\\n',' ',s)[max(0,s.find(c)-500):s.find(c)+700])); break
            else: continue
            break
for o in out: print(o[0],o[1],o[2],'forked' if o[3] else 'nofork','\n   ',o[5][:1100],'\n')
