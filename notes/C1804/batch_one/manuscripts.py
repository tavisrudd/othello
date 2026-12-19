# /// script
# dependencies = ["pymupdf>=1.25"]
# ///
"""Private Reader fragments for verified source layouts. Requires Pandoc 3."""
import base64
from collections import Counter
from html import escape, unescape
from pathlib import Path
import re
import subprocess
import sys
import unicodedata

import pymupdf

PAPERS = Path(__file__).resolve().parents[3] / 'papers'
sys.path.insert(0, str(PAPERS / 'scripts'))
import reader_batch as batch

TRACE, LISTS, GRID, LOSS, COST, ACCESS, RECON, PROFILES, RADIAL, REPAIR, BALANCE = PAPERS_IN_BATCH = (
    'balanced-trace-decoding', 'ordered-allocation-tests', 'edit-robust-summaries',
    'surviving-block-loss', 'attention-subset-cost', 'projective-block-recovery',
    'ordered-reconstruction', 'channel-information-profiles',
    'radial-moment-inversion', 'repair-prices', 'structural-balance-almost-every-start')
STEMS = {REPAIR: 'repair_prices'}
# Papers edited here since their last export. The Reader keeps the released text.
# Remove an entry when the paper is exported.
AWAITING_RELEASE = set()
PROOFS = {
    RADIAL: 'lem:rolle lem:smooth-transfer lem:adaptive-interpolation thm:risk',
    REPAIR: ('lem:expose prop:visible-circuits prop:coefficient-port prop:small-fields thm:context '
             'prop:response lem:common-direction lem:short-repair thm:ambiguity cor:gcd prop:reference '
             'prop:specified cor:depth-incidence cor:depth-bounded thm:summaries prop:weight '
             'prop:radius prop:joint thm:order'),
    RECON: 'lem:monge lem:peak-integral thm:critical thm:wide cor:full-overlap',
    PROFILES: 'lem:pair thm:profiles cor:cut thm:ends lem:prior thm:local thm:ties cor:two cor:binary-input lem:layers thm:binary prop:two-uses lem:mix lem:grid thm:deletion thm:rank-two thm:signed',
    LOSS: 'lem:path lem:partial lem:support thm:width eq:paired cor:integer lem:completion thm:algorithm prop:transport thm:sharp cor:equality prop:paired-threshold',
    COST: 'thm:seven-tokens thm:shared-slots thm:bits',
    ACCESS: 'lem:plane lem:plane-distance lem:votes lem:extract prop:star prop:integration prop:lift lem:sample lem:threshold lem:overlap prop:verification',
    TRACE: 'thm:clean lem:seven prop:vote',
    LISTS: 'lem:run lem:axes lem:row prop:columns prop:queries',
    BALANCE: 'lem:onto thm:landscape thm:convex cor:even thm:main cor:equal prop:basins prop:four',
    GRID: 'prop:states lem:boxes prop:upper lem:lower thm:sharp thm:one thm:fixed lem:ck thm:sharpscores',
}
# Reading routes for results proved across sections. Do not wrap intervening
# statements or change the scope of their proofs.
ROUTES = {
    RADIAL: {'thm:main': (4,), 'thm:fold': (3,), 'thm:settings': (7,8),
             'thm:uniform': (5,), 'thm:list': (6,)},
    REPAIR: {'thm:depth': (8,)},
    RECON: {'thm:path': (1,), 'thm:binomial': (2,), 'thm:precision': (4,)},
    PROFILES: {},
    LOSS: {},
    COST: {'thm:finished': (2,), 'thm:stream': (3,)},
    ACCESS: {'thm:access': (6, 7)},
    TRACE: {'thm:robust': (5,), 'thm:checks': (6,)},
    LISTS: {'thm:precision': (2, 3, 4, 5), 'thm:lists': (6,)},
    GRID: {'thm:scores': (3,)},
    BALANCE: {},
}
# Source spans, inclusive, from batch_review/sol-oracle.org. The route
# links are coarse section anchors, not proof wrappers or exact boundaries.
# checks:126 ends at "This proves Theorem..." before the next sentence.
# precision excludes the later separation example. lists uses earlier bounds
# and the whole endpoint argument, not only Proposition 6.1. scores includes
# the nested boxes lemma. Recheck these locators on any source update.
ARGUMENTS = {
    'thm:robust': ('protection.tex', 3, 122, (2, 3, 4)),
    'thm:checks': ('checks.tex', 18, 126, ()),
    'thm:precision': ('main.tex', 189, 483, ()),
    'thm:lists': ('main.tex', 492, 569, (2, 3, 4, 5)),
    'thm:scores': ('main.tex', 258, 346, ()),
}
# Figures drawn in TeX are cropped from the released PDF: page, top, bottom, description.
FIGURES = {
    'fig:hidden': (1, 458, 555, 'Two data sets shade the same query cells before deletion.'),
    'fig:triad': (3, 72, 259, 'Directions of three appraisals in the plane. Four balanced states attract. Thick curves separate their basins and join four sources through six saddles.'),
    'fig:hook': (6, 173, 295, 'A boundary path with six steps of each kind and the cell specified by steps i and j.'),
}
BIB = re.compile(r'\\bibitem\{([^}]+)\}(.*?)(?=\\bibitem|\\end\{thebibliography\})', re.S)
CITE = re.compile(r'\\cite(?:\[([^]]+)\])?\{([^}]+)\}')
HEAD = re.compile(r'\\(section\*?|subsection)\{([^}]+)\}(?:\s*\\label\{([^}]+)\})?')
BEGIN = re.compile(r'\\begin\{(theorem|lemma|proposition|corollary|remark|example)\}(\[(?:[^\[\]]|\[[^\]]*\])+\])?\s*\\label\{([^}]+)\}')
PROOF = re.compile(r'\\begin\{proof\}(?:\[(?:Proof|Completion of the proof) of (?:the first bound in Theorem~\\ref|Theorem~\\ref|\\eqref)\{([^}]+)\}\])?')
MATH = re.compile(r'\$([^$]+)\$|\\\((.*?)\\\)|\\\[(.*?)\\\]|\\begin\{align\*\}(.*?)\\end\{align\*\}', re.S)
EQ = re.compile(r'\\begin\{equation\}\\label\{([^}]+)\}(.*?)\\end\{equation\}', re.S)
FLOAT = re.compile(r'\\begin\{(figure|table)\}\[h?t\](.*?)\\caption\{(.*?)\}\s*\\label\{([^}]+)\}\s*\\end\{\1\}', re.S)


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def compact(s):
    return ''.join(unicodedata.normalize('NFKC', s.replace('’', "'").replace('-\n', '')).split())


def inputs(alias):
    require(alias in PAPERS_IN_BATCH, alias)
    root = (Path.home() / 'src/math-papers' / alias).resolve()

    def read(name):
        data = batch.local(root, name).read_bytes()
        if data != batch.local((PAPERS / alias).resolve(), name).read_bytes():
            require(alias in AWAITING_RELEASE, name+' differs')
            print(f'NOTE {alias}: Reader uses the released {name}', file=sys.stderr)
        return data

    stem = STEMS.get(alias, 'main')
    raw = read(stem+'.tex').decode()
    if alias == BALANCE:
        require(raw.count(r'\input{triad}') == 1, 'triad figure')
        read('triad.tex')
        raw = raw.replace(r'\input{triad}', '')
    full = re.sub(r'\\input\{([\w-]+)\}', lambda m: read(m[1]+'.tex').decode(), raw)
    if alias == REPAIR:
        require(full.count(r'\input{separations}') == 1, 'nested separations section')
        full = full.replace(r'\input{separations}', read('separations.tex').decode())
    require(r'\input' not in full, 'unexpanded input')
    disclosure = (raw if alias in (PROFILES, REPAIR) else read('disclosure.tex').decode()).split(r'\section*{AI assistance disclosure}')[1].split(r'\begin{thebibliography}')[0].strip()
    readme = (root / 'README.md').read_text().split('## AI assistance\n')[1].split('## ')[0]
    require(disclosure.split() == readme.split(), 'disclosure')
    return full, disclosure, pymupdf.open(stream=read(stem+'.pdf'), filetype='pdf')


def prepare(alias, full, disclosure, pdf):
    body, rows = batch.statements(full)
    stats = batch.compare(body, rows, pdf)
    for k in ('duplicate_labels', 'missing_targets', 'statement_link_delta', 'unresolved_pdf'):
        require(not stats[k], k)
    require(stats['aligned'] and stats['labeled'], 'statement labels')
    names = pdf.resolve_names()
    pages = [compact(p.get_text()) for p in pdf]
    if alias == COST:
        title = re.search(r'\\selectfont\s+([^\\]+)\\par\}', body)[1]
        full += r'\title{' + title + '}'
        body = body.replace(r'\textbf{Abstract.}', r'\begin{abstract}').replace(
            r'\subsection*{What does a slot buy?}', r'\end{abstract}\paragraph{What does a slot buy?}')
    meta = [re.search(r'\\'+k+r'\{([^}]+)\}', full)[1] for k in ('title','author','date')]
    meta[0] = meta[0].replace(r'\\', ' ')
    if alias == REPAIR:
        meta[0] = meta[0].replace('[5pt]\n'+r'\large\itshape ', '')
    require(all(compact(t) in pages[0] for t in meta), 'metadata')
    require(compact(disclosure) in ''.join(pages), 'PDF disclosure')
    intro, rest = body.split(r'\begin{abstract}')[1].split(r'\end{abstract}')
    main = rest.split(r'\section*{AI assistance disclosure}')[0]
    idx = {}

    def add(key, kind, n, title, dest):
        require(key not in idx and dest in names, key)
        page = names[dest]['page'] + 1
        require(compact(title) in pages[page-1], (title, page))
        idx[key] = dict(kind=kind, number=str(n), title=title, page=page, destination=dest)

    for row in rows:
        add(row['label'], row['kind'], row['number'], row['title']+' '+row['number'], row['destination'])
    for key, n in stats['equations'].items():
        add(key, 'equation', n, f'({n})', f'equation.{n}')
    headings, sections = {}, {}
    sec = sub = 0
    for m in HEAD.finditer(main):
        kind = m[1]
        if kind == 'section':
            sec += 1
            sub = 0
            n = 'A' if alias == PROFILES and m[3] == 'app:signed' else str(sec)
        elif kind == 'subsection':
            sub += 1
            n = f'{sec}.{sub}'
        else:
            require(alias == GRID and m[2] == 'Computation', m[2])
            n = ''
        key = m[3] or 'sec:'+(n or 'computation')
        if kind == 'section':
            sections[sec] = key
        headings[m[2]] = key
        add(key, kind.rstrip('*'), n, m[2] if alias == COST and kind == 'subsection' else (n+' '+m[2]).strip(), ('appendix' if n == 'A' else kind)+'.'+(n or '5'))
    for kind, _, _, key in FLOAT.findall(main):
        n = 2 if key == 'fig:hook' else 1
        add(key, kind, n, kind.title()+' '+str(n), kind+'.'+str(n))
    require(set(batch.LABEL.findall(body)) <= idx.keys(), 'unmapped labels')
    for n, (key, _) in enumerate(BIB.findall(body), 1):
        add('bib-'+key, 'citation', n, f'[{n}]', 'cite.'+key)
    links = Counter(l['nameddest'] for p in pdf for l in p.get_links() if l.get('nameddest'))
    expected = Counter(idx[k]['destination'] for k in batch.REF.findall(body))
    expected.update('cite.'+k.strip() for _, ks in CITE.findall(body) for k in ks.split(','))
    require(expected == links, (expected-links, links-expected))
    urls = {l['uri'] for p in pdf for l in p.get_links() if l.get('uri')}
    require(urls == set(re.findall(r'\\(?:href|url)\{([^}]+)\}', body)), 'URLs')
    proof_pages = [(p.number+1, m[0]) for p in pdf for m in
                   re.finditer(r'^(?:Proof|Completion of the proof)(?: of (?:(?:the first bound in )?Theorem [\d.]+|\(\d+\)))?\.', p.get_text(), re.M)]
    keys = PROOFS[alias].split()
    require((set(keys) - {'eq:paired'}) | ROUTES[alias].keys() == {r['label'] for r in rows if r['kind'] not in ('remark','example')}, 'proof coverage')
    for k, nums in ROUTES[alias].items():
        idx[k]['route'] = [sections[n] for n in nums]
        if k not in ARGUMENTS:
            continue
        name, first, last, prior = ARGUMENTS[k]
        idx[k]['prior'] = [sections[n] for n in prior]
        idx[k]['argument'] = [name, first, last]
    for k, m, (page,n) in zip(keys, PROOF.finditer(main), proof_pages, strict=True):
        previous = list(BEGIN.finditer(main[:m.start()]))[-1][3]
        require((m[1] or previous) == k, (k, previous))
        expected_title = 'Proof.'
        if m[1]:
            expected_title = re.sub(r'~?\\(eqref|ref)\{[^}]+\}',
                lambda ref: '('+idx[k]['number']+')' if ref[1]=='eqref' else ' '+idx[k]['number'],
                m[0].split('[')[1][:-1]) + '.'
        require(n == expected_title, (k, n, expected_title))
        idx['proof-'+k] = dict(kind='proof', page=page, number='', proof=k,
                               title=expected_title)
    return idx, headings, meta, intro, main


def labels(alias):
    full, disclosure, pdf = inputs(alias)
    with pdf:
        return prepare(alias, full, disclosure, pdf)[0]


def article(alias):
    full, disclosure, pdf = inputs(alias)
    with pdf:
        idx, headings, (title, author, date), intro, main = prepare(alias, full, disclosure, pdf)
        images = {}
        if alias in (GRID, BALANCE):
            keys = [k for _, _, _, k in FLOAT.findall(main)]
            for key, (page, top, bottom, alt) in ((k, FIGURES[k]) for k in keys if k in FIGURES):
                require(idx[key]['page'] == page, key)
                p = pdf[page-1]
                clip = pymupdf.Rect(75, top, p.rect.width-75, bottom)
                pix = p.get_pixmap(clip=clip, dpi=190)
                data = base64.b64encode(pix.tobytes('png')).decode()
                images[key] = f'<img src="data:image/png;base64,{data}" alt="{alt}" style="max-width:100%">'

    tags = {}
    def token(html, inline=False):
        key = f'MANUSCRIPTMARK{len(tags)}END'
        tags[key] = html
        return key if inline else '\n\n'+key+'\n\n'

    def heading(m):
        key = headings[m[2]]
        h = 'h4' if m[1] == 'subsection' else 'h2'
        return token(f'<{h} id="{key}">{escape(idx[key]["title"])}</{h}>')

    def statement(m):
        k = m[3]
        suffix = ''
        if m[2]:
            # A credit such as [Author {\cite[Lemma~1]{key}}] keeps its link.
            text = re.sub(r'\{(\\cite(?:\[[^]]*\])?\{[^}]+\})\}', r'\1', m[2][1:-1])
            marks = []
            text = CITE.sub(lambda c: marks.append(cite(c)) or marks[-1], text)
            suffix = ' (' + escape(text) + ')'
        return token(f'<div class="statement" id="{k}" data-for="{k}">'
                     f'<h3><a href="#{k}">{idx[k]["title"]}</a>{suffix}</h3>')

    proofs = iter(PROOFS[alias].split())
    def proof(m):
        k = next(proofs)
        text = idx['proof-'+k]['title']
        n = idx[k]['number']
        if m[1]:
            text = text.replace(n, f'<a href="#{k}">{n}</a>')
        # The second bound has an equation-labelled proof. Keep its own
        # notation scope while exposing both parts from the theorem.
        owner, part = k, ''
        if alias == LOSS and k in ('thm:width', 'eq:paired'):
            owner = 'thm:width'
            part = ' data-part="1"' if k == owner else ' data-part="2"'
        return token(f'<div class="written" id="proof-{k}" data-for="{owner}"{part}><h4>{text}</h4>')

    def floating(m):
        kind, content, caption, k = m.groups()
        art = token(images[k]) if kind == 'figure' else content
        return (token(f'<figure id="{k}">') + art + token(f'<figcaption>{idx[k]["title"]}: ')
                + caption + token('</figcaption></figure>'))

    def ref(m):
        k = m[2]
        n = idx[k]['number']
        return token(f'<a href="#{k}">{f"({n})" if m[1]=="eqref" else n}</a>', True)

    def cite(m):
        parts = [f'<a href="#bib-{k}">{idx["bib-"+k]["number"]}</a>'
                 for k in map(str.strip,m[2].split(','))]
        note = ', '+escape(m[1].replace('~',' ').replace('--','–').replace(r'\S','§')) if m[1] else ''
        return token('['+', '.join(parts)+note+']', True)

    display_title = escape(title)
    if alias == REPAIR:
        subtitle = re.search(r'\\large\\itshape ([^}]+)\}', full)[1]
        display_title = display_title.removesuffix(escape(subtitle)).rstrip() + ' <br>' + escape(subtitle)
    raw = token(f'<h1 id="paper-start">{display_title}</h1>'
                f'<p class="byline">{escape(author)} · {escape(date)}</p><h4>Abstract</h4>') + intro + main
    raw += token('<h2 id="ai-assistance-disclosure">AI assistance disclosure</h2>'
                 f'<p>{escape(disclosure,quote=False)}</p>'
                 '<h2 id="references">References</h2><ol class="bibliography">')
    for k, content in BIB.findall(full):
        raw += token(f'<li id="bib-{k}">') + content + token('</li>')
    raw += token('</ol>')
    if alias == COST:
        # Pandoc otherwise prints the booktabs rule range inside the table.
        raw = raw.replace(r'\cmidrule(l){2-4}', '')
    raw = HEAD.sub(heading, raw)
    raw = BEGIN.sub(statement, raw)
    raw = re.sub(r'\\end\{(?:theorem|lemma|proposition|corollary|remark|example)\}',lambda _: token('</div>'), raw)
    raw = PROOF.sub(proof, raw)
    qed = '<span class="qed" aria-label="End of proof">□</span>'
    raw = re.sub(r'\\end\{proof\}', lambda _: token(qed+'</div>'),raw)
    raw = re.sub(r'\\qed\b', lambda _: token(qed,True),raw)
    raw = FLOAT.sub(floating,raw)
    raw = re.sub(r'\\paragraph\{([^}]+)\}',lambda m:r'\textbf{'+m[1]+'} ',raw)
    raw = re.sub(r'\\(eqref|ref)\{([^}]+)\}',ref,raw)
    raw = CITE.sub(cite,raw)
    macros = dict(re.findall(r'\\newcommand\{(\\\w+)\}\{(.*)\}',full))
    if alias == RECON:
        require(r'\DeclareMathOperator{\TV}{TV}' in full, 'total variation operator')
        macros[r'\TV'] = r'\operatorname{TV}'
    def expand(tex):
        return re.sub(r'\\[a-zA-Z]+',lambda m:'{'+macros[m[0]]+'}' if m[0] in macros else m[0],tex)

    def equation(m):
        k = m[1]
        return token(f'<div class="equation" id="{k}"><div class="expressions">'
                     f'<div>\\[{escape(expand(m[2].strip()))}\\]</div></div>'
                     f'<a href="#{k}">{idx[k]["title"]}</a></div>')

    def math(m):
        tex = expand(m[m.lastindex].strip())
        # KaTeX rejects the explicit intercolumn glue in the two-list example.
        # Retain both alignments and all cells with default array spacing.
        if alias == LISTS:
            tex = tex.replace(r'\begin{array}{c@{\quad}l}', r'\begin{array}{cl}')
        if m.lastindex == 4:
            tex = r'\begin{aligned}'+tex+r'\end{aligned}'
        return (r'\('+tex+r'\)') if m.lastindex <= 2 else (r'\['+tex+r'\]')

    # A trailing equation label denotes the same display as a leading one.
    raw = re.sub(r'(\\begin\{equation\})((?:(?!\\end\{equation\}).)*?)(\\label\{[^}]+\})\s*(\\end\{equation\})',
                 r'\1\3\2\4', raw, flags=re.S)
    expected_math = [math(m) for m in MATH.finditer(EQ.sub(lambda m:r'\['+m[2]+r'\]',raw))]
    raw = EQ.sub(equation,raw)
    # The desk and the offline matcher both walk element children of the paper.
    def expression(m):
        value = escape(math(m))
        if m.lastindex <= 2:
            return token(value, True)
        return token(f'<div class="expressions"><div>{value}</div></div>')
    raw = MATH.sub(expression,raw)
    run = subprocess.run(['pandoc','--sandbox','-f','latex','-t','html','--mathjax',
                          '--wrap=none','--fail-if-warnings'], input=raw, text=True,
                         capture_output=True, timeout=20)
    require(not run.returncode, run.stderr[:300])
    html = re.sub(r'<p>(MANUSCRIPTMARK\d+END)</p>', r'\1',run.stdout)
    for key, block in reversed(tags.items()):
        require(html.count(key)==1, 'markup '+key)
        html = html.replace(key,block)
    fragments = batch.Fragments()
    fragments.feed(html)
    require(all(fragments.ids[k]==1 for k in idx), ('fragment ids', [k for k in idx if fragments.ids[k]!=1]))
    require(not fragments.links.keys()-fragments.ids.keys(), 'broken links')
    links = Counter(batch.REF.findall(full))
    links.update('bib-'+k.strip() for _, ks in CITE.findall(full) for k in ks.split(','))
    links.update(k for k,v in idx.items() if v['kind'] in ('equation','theorem','lemma','proposition','corollary','remark','example'))
    require(links == fragments.links, (links-fragments.links,fragments.links-links))
    require(expected_math == [m[0] for m in MATH.finditer(unescape(html))], 'math payload')
    require(html.count('<table')==full.count(r'\begin{tabular}'), 'table count')
    return html+'<script id="notation" type="application/json">[]</script>'


if __name__ == '__main__':
    for paper in PAPERS_IN_BATCH:
        print(paper, len(labels(paper)), 'labels,', len(article(paper)), 'characters')
