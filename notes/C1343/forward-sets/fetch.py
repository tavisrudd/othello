import json,sys,time,urllib.request,urllib.parse
def get(u):
    for i in range(5):
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'lit-audit-client'}),timeout=60)
            return json.load(r)
        except Exception as e:
            time.sleep(3+3*i); err=e
    raise err
def oa(wid,out):
    recs=[];cur='*'
    while cur:
        d=get(f"https://api.openalex.org/works?filter=cites:{wid}&per-page=200&cursor={cur}&select=id,doi,title,publication_year,abstract_inverted_index")
        for w in d['results']:
            ab=''
            if w.get('abstract_inverted_index'):
                pos=[(p,t) for t,ps in w['abstract_inverted_index'].items() for p in ps]; ab=' '.join(t for p,t in sorted(pos))
            recs.append({'id':w['id'],'doi':w.get('doi'),'title':w.get('title') or '','year':w.get('publication_year'),'abstract':ab})
        cur=d['meta'].get('next_cursor')
        if not d['results']: break
    json.dump(recs,open(out,'w')); print(out,len(recs),sum(1 for r in recs if r['abstract']))
def ss(doi,out):
    recs=[];off=0
    while True:
        d=get(f"https://api.semanticscholar.org/graph/v1/paper/DOI:{doi}/citations?fields=title,year,abstract,externalIds&limit=500&offset={off}")
        for c in d.get('data',[]):
            p=c['citingPaper']; recs.append({'id':p.get('paperId'),'doi':(p.get('externalIds') or {}).get('DOI'),'arxiv':(p.get('externalIds') or {}).get('ArXiv'),'title':p.get('title') or '','year':p.get('year'),'abstract':p.get('abstract') or ''})
        if 'next' in d: off=d['next']; time.sleep(2)
        else: break
    json.dump(recs,open(out,'w')); print(out,len(recs),sum(1 for r in recs if r['abstract']))
if sys.argv[1]=='oa': oa(sys.argv[2],sys.argv[3])
else: ss(sys.argv[2],sys.argv[3])
