import json,re,sys,time,urllib.request
RX=re.compile(r'exception|exceptional|incomplete addition|comb|fixed-base|fixed base',re.I)
def get(u):
    req=urllib.request.Request(u,headers={"User-Agent":"lit-audit-client/1.0"})
    return json.load(urllib.request.urlopen(req,timeout=60))
mode,ident=sys.argv[1],sys.argv[2]
titles=[]
if mode=="oa":
    cur="*"
    while cur and len(titles)<200:
        d=get(f"https://api.openalex.org/works?filter=cites:{ident}&per-page=100&cursor={cur}")
        titles+= [(w["display_name"] or "",w.get("doi"),w.get("publication_year")) for w in d["results"]]
        cur=d["meta"].get("next_cursor") if d["results"] else None
else:
    off=0
    while len(titles)<200:
        d=get(f"https://api.semanticscholar.org/graph/v1/paper/DOI:{ident}/citations?fields=title,externalIds,year&limit=100&offset={off}")
        rows=d.get("data",[])
        titles+=[((r["citingPaper"].get("title") or ""),(r["citingPaper"].get("externalIds") or {}).get("DOI"),r["citingPaper"].get("year")) for r in rows]
        if "next" not in d or not rows: break
        off=d["next"]; time.sleep(3)
titles=titles[:200]
print("set size fetched:",len(titles))
for t,doi,y in titles:
    if RX.search(t): print("HIT:",y,doi,"|",t[:150])
