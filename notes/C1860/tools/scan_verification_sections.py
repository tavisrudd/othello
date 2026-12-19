import tomllib,re,pathlib
reg=tomllib.loads(open('papers/repositories.toml').read())
pat=re.compile(r'formal(?!ly)|verif|\blean\b|cross-check|proof source|provenance|reproducib|computational (evidence|record|check)|trust|artifact|replay|evidence|\bchecks?\b|certificat',re.I)
n=0
for r in reg['repository']:
    if r['disposition']!='active':continue
    root=pathlib.Path(r['source'])
    for t in sorted(root.rglob('*.tex')):
        rel=t.relative_to(root)
        if any(x in rel.parts for x in('visual_proof','notation','.lake','lean','.venv')):continue
        s=t.read_text(errors='ignore')
        if '\\begin{document}' not in s:continue
        n+=1
        strip=lambda x:re.sub(r'(?m)(?<!\\)%.*','',x)
        def ex(m):
            for q in (t.parent/(m[1]+'.tex'),t.parent/m[1],root/(m[1]+'.tex')):
                if q.is_file(): return re.sub(r'\\(?:input|include)\{([^}]+)\}',ex,strip(q.read_text()))
            return ''
        f=re.sub(r'\\(?:input|include)\{([^}]+)\}',ex,strip(s))
        app=f.find('\\appendix');app=app if app>=0 else 10**9
        bib=f.find('\\begin{thebibliography}');bib=bib if bib>=0 else len(f)
        H=[(m.start(),m[1],' '.join(m[2].split())) for m in re.finditer(r'\\(section\*?|subsection\*?|paragraph)\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}',f)]
        main=[h for h in H if h[0]<min(app,bib)]
        for i,(pos,k,title) in enumerate(main):
            if pat.search(title) and 'AI ' not in title:
                lvl=0 if k.startswith('section') else 1 if k.startswith('sub') else 2
                end=next((h[0] for h in main[i+1:] if (0 if h[1].startswith('section') else 1 if h[1].startswith('sub') else 2)<=lvl),min(app,bib))
                after=[h[2] for h in main[i+1:] if h[1].startswith('section') and 'AI ' not in h[2]]
                w=len(re.sub(r'\\[a-zA-Z]+|[{}$&\\]',' ',f[pos:end]).split())
                print(f'{rel if str(rel).count("/") else ""} {r["name"]} | {k} | {title[:80]} | {w}w | {len(after)} after: {after[:2]}')
print(n,'manuscripts')
