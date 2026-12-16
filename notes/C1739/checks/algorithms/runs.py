import json,glob,os,re
al='attention-subset-cost ordered-reconstruction private-multisampling radial-moment-inversion projective-block-recovery balanced-trace-decoding ordered-allocation-tests weighted-sphere-moments phasor-moments phasor-recurrences'.split()
for day in ('12','13','14','15','16'):
    for f in sorted(glob.glob(os.path.expanduser(f'~/.codex/sessions/2026/12/{day}/*.jsonl'))):
        with open(f) as h:
            m=json.loads(next(h))['payload']; src=m.get('source')
            if not isinstance(src,dict) or 'subagent' not in src: continue
            sp=src['subagent'].get('thread_spawn',{})
            model=set();ans=[];hit={a:0 for a in al};n=0;ft=None
            for l in h:
                n+=1
                for a in al:
                    if 'papers/'+a in l: hit[a]+=1
                if '"turn_context"' in l[:120]: model.add(json.loads(l)['payload'].get('model'))
                if '"final_answer"' in l:
                    p=json.loads(l)['payload']
                    if p.get('role')=='assistant': ans.append(' '.join(c.get('text','') for c in p.get('content',[])))
            t=' '.join(ans)
            rec=re.findall(r'(?i)(minor revision|major revision|accept|reject)',t)
            if rec and max(hit.values())>0 or re.search(r'(?i)referee report|cold (literary|referee|read)',t):
                a=max(hit,key=hit.get)
                print(day,os.path.basename(f)[8:27],sp.get('agent_path'),model,a if hit[a] else '-',n,len(ans),sorted(set(x.lower() for x in rec)))
