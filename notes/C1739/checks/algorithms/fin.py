import json,sys,glob,os
for t in sys.argv[1:]:
    f=glob.glob(os.path.expanduser(f'~/.codex/sessions/2026/12/*/*{t}*.jsonl'))[0]
    n=0
    for l in open(f):
        if '"final_answer"' in l:
            p=json.loads(l)['payload']
            if p.get('role')=='assistant':
                n+=1; s=' '.join(c.get('text','') for c in p.get('content',[])); print('##',t,n,len(s)); print(s[:2600]); print()
                if n==1: break
