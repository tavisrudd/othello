import json,sys,collections
f='/home/tavis/.gemini/antigravity-cli/brain/8a320e78-105b-489c-89da-b83ed9154aa5/.system_generated/logs/transcript_full.jsonl'
n=0;c=collections.Counter()
for i,l in enumerate(open(f)):
    try:d=json.loads(l)
    except: continue
    s=json.dumps(d)
    c[d.get('type')]+=1
    if i<2: print(i,s[:700])
    if 'C1596' in s:
        n+=1
        if n<14: print(i,d.get('type'),d.get('created_at') or d.get('timestamp'),s[max(0,s.find('C1596')-200):s.find('C1596')+250])
print(c,n)
import re
t=open(f).read(); print(collections.Counter(re.findall(r'(?:gemini|claude|gpt|Gemini|Claude)[- ][0-9A-Za-z.\-]+(?: Pro| Flash)?',t)).most_common(15))
