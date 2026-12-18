# /// script
# dependencies = ["pylatexenc==2.10"]
# ///
"""Review notation in a TeX guide or a previously rendered native guide bundle."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re

from guide_candidates import candidates
from guide_symbols import HERE, paper_symbols, unique
import guide_tex

MATH = re.compile(r'\$([^$]+)\$|\\\((.*?)\\\)|\\\[(.*?)\\\]', re.S)


def inventory(pages, tex):
    """Retain block coordinates so moves and additions can be compared offline."""
    found = {}
    for page in pages:
        number = str(page['number'])
        index = Counter()
        def collect(scope, expression):
            if expression:
                found.setdefault(scope, []).append(expression)
        for value in [page['title'], page.get('deck', '')]:
            for m in MATH.finditer(value):
                collect(number, m[m.lastindex])
        for block in page['blocks']:
            kind, col, value = (block[k] for k in ('kind','column','value'))
            if kind == 'diagram':
                continue
            scope = number
            if col:
                index[col] += 1
                scope += f'.{col}.{index[col]}'
            if kind == 'table':
                for row in value[1:]:
                    for cell in row[1:]:
                        collect(scope, cell)
            elif tex or value.startswith(r'\['):
                for m in MATH.finditer(value):
                    collect(scope, m[m.lastindex])
            elif kind == 'equation':
                collect(scope, value)
            else:
                for run in block.get('runs', []):
                    if run.get('italic') and re.fullmatch(r'H[cer]?|[cehrs]',run['text']):
                        collect(scope, run['text'])
                for token in re.findall(r'3c≤30|c≤10|(?<![A-Za-z0-9_])[A-Za-z][₀-₉ᵢⱼₖ]+',value):
                    collect(scope, token)
    if not tex:
        subs = '₀₁₂₃₄₅₆₇₈₉ᵢⱼₖ'
        def normalize(s):
            s = s.replace('𝒰',r'\mathcal{U}').replace('²','^2')
            return re.sub('['+subs+']+',lambda m:'_{'+''.join('0123456789ijk'[subs.index(c)] for c in m[0])+'}',s)
        found = {k:list(map(normalize,v)) for k,v in found.items()}
    return found


def choices(entries):
    result = defaultdict(list)
    for e in entries:
        for f in e['forms']:
            result[f].append([e['scope'],f,e['title']])
    return result


def review(runs, scopes, entries):
    lookup = choices(entries)
    rows, used = [], set()
    for key, expressions in runs.items():
        parts = key.split('.')
        active = {}
        for i in range(1,len(parts)+1):
            scope = '.'.join(parts[:i])
            for f in scopes.get(scope,{}):
                active[f] = scope
        for f, scope in active.items():
            if any(f in s for s in expressions):
                used.add((scope,f))
        for token in dict.fromkeys(f for s in expressions for f in candidates(s)):
            base = re.sub(r'\^(?:\{[^{}]*\}|\\[a-zA-Z]+|.)$', '', token)
            if token in active or base in active:
                state, options = 'bound', []
            else:
                options = lookup.get(token) or lookup.get(base,[])
                state = {0:'unresolved',1:'suggested'}.get(len(options),'ambiguous')
            rows.append(dict(block=key, spelling=token, state=state, options=options))
    unused = [[k,f] for k,v in scopes.items() for f in v if (k,f) not in used]
    return dict(counts=dict(Counter(r['state'] for r in rows)), candidates=rows,
                absent_spellings=unused)


def changed(before, after):
    return sorted(k for k in before.keys() | after.keys() if before.get(k)!=after.get(k))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path, help='guide TeX source or native bundle directory')
    parser.add_argument('--against', type=Path, help='previous bundle directory')
    parser.add_argument('--init', metavar='READER-SLUG', help='create an empty sibling notation.json')
    args = parser.parse_args()
    path = args.input.resolve()
    if path.is_dir():
        data = json.loads((path/'guide.json').read_text())
        source = HERE.parents[1]/data['guide_source']
        raw = guide_tex.expand(source,source.parent).encode() if source.suffix=='.tex' else source.read_bytes()
        if sha256(raw).hexdigest()!=data['source_sha256']:
            parser.error('Source changed. Rebuild this bundle before reviewing it.')
        alias, runs = data['alias'], data['math_runs']
        titles = [p['title'] for p in data['plates']]
    elif path.suffix=='.tex':
        source = path
        alias = path.parent.parent.name
        pages = guide_tex.parse(source)[0]
        titles = [p['title'] for p in pages]
        runs = inventory(pages,True)
    else:
        parser.error('Use a rendered bundle for executable HTML guides.')
    sidecar = source.with_name('notation.json')
    if args.init:
        with sidecar.open('x') as fp:
            json.dump(dict(slug=args.init,titles=titles,plates={}),fp,indent=2,ensure_ascii=False)
            fp.write('\n')
    data = json.loads(sidecar.read_text(),object_pairs_hook=unique) if sidecar.exists() else {}
    scopes = data.get('plates',{})
    entries = paper_symbols(alias)
    report = review(runs,scopes,entries)
    known = {(e['scope'],f) for e in entries for f in e['forms']}
    report['broken_references'] = [[k,f,target] for k,bindings in scopes.items()
        for f,target in bindings.items() if isinstance(target,list) and tuple(target) not in known]
    report.update(alias=alias,missing_map=not data,titles_changed=data.get('titles')!=titles,
                  current_titles=titles)
    if args.against:
        old = json.loads((args.against/'guide.json').read_text())
        if old['alias']!=alias:
            parser.error('Comparison bundle belongs to another paper')
        report['changed_blocks'] = changed(old['math_runs'],runs)
        old_entries = old.get('notation',{}).get('plates',{})
        previous = review(old['math_runs'],old_entries,entries)
        report['previous_counts'] = previous['counts']
        old_tokens = {(r['block'],r['spelling']) for r in previous['candidates']}
        for r in report['candidates']:
            r['new'] = (r['block'],r['spelling']) not in old_tokens
        report['binding_delta'] = sum(map(len,data.get('plates',{}).values()))-sum(map(len,old_entries.values()))
    print(json.dumps(report,indent=2,ensure_ascii=False))


if __name__=='__main__':
    main()
