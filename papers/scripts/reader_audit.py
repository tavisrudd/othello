# /// script
# dependencies = ["beautifulsoup4", "html5lib", "quickjs", "pylatexenc==2.10"]
# ///
"""Audit Reader notation offline, including the real lexical matcher."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re

from bs4 import BeautifulSoup, NavigableString
import quickjs

import paper_routes
from reader_notation import glossary

PAPERS = Path(__file__).resolve().parents[1]
DESK = PAPERS.parent / "notes/C1804/desk.js"


def matcher(contexts=False):
    # Use only the trusted local matcher. Never evaluate scripts from an input page.
    js = DESK.read_text()
    def between(start, end):
        i = js.index(start)
        return js[i:js.index(end, i)]
    body = between('const rawMath=', 'function definitionBox(')
    needle = 'tex+=token;i+=token.length;'
    if body.count(needle) != 1:
        raise ValueError('Review the unmatched-token probe against desk.js')
    # With an empty scope the UI skips decoration. Still inventory those tokens.
    body = body.replace("if(!scope.size)continue;", "")
    body = body.replace(needle, 'missed.push(token);' + needle)
    if contexts:
        hit = 'const id=scope.get(form);'
        if body.count(hit) != 1:
            raise ValueError('Review the context probe against desk.js')
        body = body.replace(hit, hit + 'record(source,i,form,id);').replace(
            'missed.push(token);', 'missed.push(token);record(source,i,token,null);')
    code = r"""(input=>{
      const {symbols,profile,items}=JSON.parse(input);
      const paper={children:[]}, NodeFilter={SHOW_TEXT:4}, missed=[];
      const document={createTreeWalker:block=>{
        let i=0; return {nextNode:()=>block.nodes[i++]};
      }};
      for(const item of items){
        const block={id:item.id,parentElement:paper,nodes:[],
          matches:tags=>tags.split(',').includes(item.tag)};
        for(const [ids,data] of item.nodes){
          let parentElement=block;
          for(const id of ids)parentElement={id,parentElement};
          block.nodes.push({data,parentElement});
        }
        paper.children.push(block);
      }
    """ + between('const definitions=new Map()', 'function identify(') + body + between(
        'const blocks=[...paper.children]', 'function renderBlock(') + r"""
      const hits=[], gaps=[], occurrences=[];
      let location;
      function record(source,offset,token,id){
        if(id===null&&!/^[A-Za-z]+$|^\\[A-Za-z]+$/.test(token))return;
        occurrences.push({location,source,offset,token,id});
      }
      for(const [i,block] of blocks.entries()){
        location=[i,sections.get(block),paragraphScopes.get(block),block.id];
        missed.length=0;
        markNotation(block,sections.get(block));
        for(const node of block.nodes){
          for(const m of node.data.matchAll(/\\htmlData\{symbol=(\d+),form=(\d+)\}/g))
            hits.push([+m[1],+m[2],i]);
        }
        gaps.push([location,missed.filter(x=>/^[A-Za-z]+$|^\\[A-Za-z]+$/.test(x))]);
      }
      return JSON.stringify(occurrences.length?{hits,gaps,contexts:occurrences}:{hits,gaps});
    })"""
    return quickjs.Context().eval(code)


def blocks(article):
    for block in article.find_all(recursive=False):
        if block.name == "script":
            continue
        nodes = []
        for text in block.descendants:
            if type(text) is not NavigableString or not (r'\(' in text or r'\[' in text):
                continue
            ids = []
            for parent in text.parents:
                if parent is block:
                    break
                if parent.get("id"):
                    ids.append(parent["id"])
            nodes.append((ids[::-1], str(text)))
        yield dict(tag=block.name, id=block.get("id", ""), nodes=nodes)


def audit(page, run, only=None):
    html = page.read_text()
    profile = json.loads(html.split('id="sources" type="application/json">', 1)[1]
                         .split('</script>', 1)[0])["profile"] or {}
    alias = profile.get("directory", "conference-noise-metastability").strip("./")
    alias = "ame_lu" if alias == "ame-lu" else alias
    if only and alias != only:
        return
    if not re.fullmatch(r'[\w-]+', alias):
        raise ValueError(f"Invalid paper directory {alias}")
    if page.with_name("desk.js").read_bytes() != DESK.read_bytes():
        raise ValueError(f"{alias} matcher differs from the build source")
    doc = BeautifulSoup(html, "html5lib")
    article = doc.find(id="paperText")
    ids = Counter(el['id'] for el in article.select('[id]'))
    symbols = json.loads(doc.find(id="notation").string)
    errors = []
    for key in profile.get('notationScopes', []):
        if ids[key] != 1:
            errors.append(f"invalid paragraph scope {key}")
    labels = {}
    forms = set()
    for entry in symbols:
        for field in ("scope", "source"):
            key = entry[field]
            if ids[key] != 1:
                errors.append(f"{field} {key} occurs {ids[key]} times")
            labels[key] = dict(kind="", number="")
        for spelling in entry["forms"]:
            pair = (entry["scope"], spelling)
            if pair in forms or not spelling:
                errors.append(f"duplicate or empty spelling {pair}")
            forms.add(pair)
    path = PAPERS / alias / 'notation/symbols.tex'
    if path.exists():
        authored = glossary(labels, [path])
        def content(records):
            return [{k:v for k,v in row.items() if k not in ('frame','origin')} for row in records]
        if content(authored) != content(symbols):
            errors.append("paper notation differs from the built Reader")
    items = list(blocks(article))
    data = json.loads(run(json.dumps(dict(symbols=symbols, profile=profile, items=items))))
    hits = Counter((i, j) for i, j, block in data["hits"])
    used = {i for i,j in hits}
    counts = Counter(token for _, tokens in data["gaps"] for token in tokens)
    for target in article.select(".diagram-symbol"):
        if (target.get("data-scope"), target.get("data-spelling")) not in forms:
            errors.append("unknown diagram spelling " + str(target.get("data-spelling")))
    return dict(paper=alias, paper_owned=path.exists(), errors=sorted(set(errors)),
                definitions=len(symbols), used=len(used), spellings=len(forms),
                matched_spellings=len(hits), occurrences=len(data["hits"]),
                unused=[(r["scope"], r["forms"][0]) for i,r in enumerate(symbols) if i not in used],
                candidates=counts.most_common(), symbols=symbols, **data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--paper')
    parser.add_argument('--json', action='store_true')
    parser.add_argument('--contexts', action='store_true',
                        help='include formula, JS offset, token, symbol index (null for gaps) and block location in JSON')
    parser.add_argument('--site', type=Path, default=PAPERS / "summary")
    args = parser.parse_args()
    if args.contexts and not args.json:
        parser.error('--contexts requires --json')
    run = matcher(args.contexts)
    reports = []
    for page in paper_routes.pages(args.site / 'paper', '*/read/index.html'):
        report = audit(page, run, args.paper)
        if report:
            reports.append(report)
    if not reports:
        parser.error("no matching Reader")
    if args.json:
        print(json.dumps(reports, ensure_ascii=False))
    else:
        for r in reports:
            print(f"{r['paper']} ({'paper' if r['paper_owned'] else 'embedded'}) "
                  f"{r['used']}/{r['definitions']} definitions used, "
                  f"{r['matched_spellings']}/{r['spellings']} spellings, "
                  f"{r['occurrences']} matches, {len(r['errors'])} errors")
            for error in r['errors'][:5]:
                print(" ", error)
    return int(any(r['errors'] for r in reports))


if __name__ == "__main__":
    raise SystemExit(main())
