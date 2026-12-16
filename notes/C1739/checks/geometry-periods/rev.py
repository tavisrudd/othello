import json,glob,sys,re
for pre in sys.argv[1:]:
    for f in glob.glob('/home/tavis/.codex/sessions/2026/12/*/*%s*.jsonl'%pre):
        models=set();first=None;sub=None;n=0
        for l in open(f):
            try:d=json.loads(l)
            except:continue
            p=d.get('payload',{}) if isinstance(d.get('payload'),dict) else {}
            if d.get('type')=='session_meta': sub={k:(p.get(k) if not isinstance(p.get(k),(dict,list)) else json.dumps(p.get(k))[:300]) for k in('id','source','agent_nickname','agent_role','forked_from_id','timestamp')}
            if p.get('model'): models.add((p['model'],p.get('effort')))
            if p.get('type')=='message' and p.get('role')=='user':
                t=json.dumps(p.get('content'))
                n+=1
                if n<=4 and 'AGENTS.md' not in t[:300] and first is None: first=t[:1500]
            if p.get('type') in('agent_message_received','inter_agent') : first=first or json.dumps(p)[:1500]
        print(f.split('/')[-1],models,n,sub,'\n  ',first,'\n')
