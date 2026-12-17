"""Render the published skewness-k3 manuscript and index its PDF landmarks."""
from collections import Counter
from html import escape
import json
from pathlib import Path
import re
import subprocess
import unicodedata

import pymupdf
import notation

ROOT = Path.home() / 'src/math-papers/skewness-k3'
PDF = ROOT / 'main.pdf'

TITLES = {
    'thm:central-density': 'The density of sample skewness at zero',
    'prop:spherical-density': 'The spherical integral',
    'cor:corner': 'The corner at zero',
    'prop:absolute-residue': 'The residue on the K3 surface',
    'prop:real-cycle': 'Projection of the real cycle',
    'prop:cm-scale': 'The differential scale',
    'prop:cm-descent': 'Galois descent of the scale',
    'prop:odd-valuations': 'Valuations at odd primes',
    'lem:intervals': 'Certified intervals',
}
HEADINGS = {
    'The small-sample problem.': 'part:small-sample',
    'Why six?': 'part:why-six',
    'Two products and one Kummer surface': 'sub:products',
    'Galois descent': 'sub:descent',
    'The residue in six coordinates': 'sub:coordinates',
    'The fibres at three and five': 'sub:fibres',
    'Comparison in the common field': 'sub:comparison',
    'Polynomial part.': 'part:polynomial',
    'Off the caps.': 'part:off-caps',
    'In the caps.': 'part:in-caps',
    'Gamma value.': 'part:gamma',
    'Finite arithmetic.': 'part:arithmetic',
}
KINDS = 'theorem|proposition|corollary|lemma'
LANDMARK = re.compile(
    r'\\(?P<heading>section|subsection\*|paragraph)\{(?P<title>[^}]+)\}'
    rf'|\\begin\{{(?P<env>{KINDS}|equation)\}}'
    r'|\\begin\{proof\}(?:\[Proof of \w+~\\ref\{(?P<owner>[^}]+)\}\])?')


def source_text():
    main = (ROOT/'main.tex').read_text()
    return re.sub(r'\\input\{(real|cycle|odd|bounds|(?:real|cycle|odd)-refs)\}',
                  lambda m: (ROOT/(m[1]+'.tex')).read_text(), main)


def macros():
    main = (ROOT/'main.tex').read_text()
    result = dict(re.findall(r'^\\newcommand\{(\\\w+)\}\{(.+)\}$', main, re.M))
    for name, operator in re.findall(r'\\DeclareMathOperator\{(\\\w+)\}\{(\w+)\}', main):
        result[name] = r'\operatorname{'+operator+'}'
    return result


def labels(source=None):
    source = source or source_text()
    with pymupdf.open(PDF) as pdf:
        pages = {k: v['page']+1 for k, v in pdf.resolve_names().items()}
        texts = [unicodedata.normalize('NFKC', page.get_text()) for page in pdf]
    # amsthm does not create proof destinations. Match printed headings in order.
    proofs = iter((i, hit[0]) for i, text in enumerate(texts, 1)
                  for hit in re.finditer(r'\bProof(?: of \w+ \d+\.\d+)?\.', text))
    counts, index = Counter(), {}
    last = None
    for m in LANDMARK.finditer(source):
        kind = (m['heading'] or m['env'] or 'proof').rstrip('*')
        title = m['title']
        dest = None
        if kind == 'proof':
            target = m['owner'] or last
            key = 'proof-'+target
            number = index[target]['number']
            title = 'Proof of '+index[target]['kind'].title()+' '+number
            page, printed = next(proofs)
            assert printed == (title+'.' if m['owner'] else 'Proof.'), key
        elif kind in ('subsection', 'paragraph'):
            counts['star'] += 1
            key, number = HEADINGS[title], ''
            dest = f'section*.{counts["star"]}'
        else:
            key = re.match(r'\\label\{([^}]+)\}', source[m.end():])[1]
            if kind in ('section', 'equation'):
                counts[kind] += 1
                if kind == 'section':
                    counts['theorem'] = 0
                number = str(counts[kind])
                dest = kind+'.'+number
                title = title or 'Equation '+number
            else:
                last = key
                counts['theorem'] += 1
                number = f'{counts["section"]}.{counts["theorem"]}'
                dest = 'theorem.'+number
                title = TITLES[key]
        if dest:
            page = pages[dest]
        assert key not in index, key
        index[key] = dict(kind=kind, title=title, number=number, page=page, destination=dest)
    assert next(proofs, None) is None
    assert set(re.findall(r'\\label\{([^}]+)\}', source)) <= index.keys()
    assert {k[6:] for k in index if k.startswith('proof-')} == TITLES.keys()
    return index


def article(dest):
    source = source_text()
    index = labels(source)
    title, author, date = (escape(re.search(r'\\'+name+r'\{([^}]+)\}', source)[1])
                           for name in ('title', 'author', 'date'))
    abstract, body = source.split(r'\begin{abstract}')[1].split(r'\end{abstract}')
    raw, references = body.split(r'\input{disclosure}')
    disclosure = (ROOT/'disclosure.tex').read_text().split(r'\section*{AI assistance disclosure}')[1].strip()
    entries = dict(re.findall(r'\\bibitem\{([^}]+)\}(.*?)(?=\\bibitem|\\end\{thebibliography\})',
                              references, re.S))
    tags = {}

    def mark(html, inline=False):
        token = f'SKEWREADER{len(tags)}END'
        tags[token] = html
        return token if inline else '\n\n'+token+'\n\n'

    def heading(m):
        key = m[3] or HEADINGS[m[2]]
        tag = {'section': 'h2', 'subsection*': 'h3', 'paragraph': 'h4'}[m[1]]
        prefix = index[key]['number']+' ' if tag == 'h2' else ''
        return mark(f'<{tag} id="{key}">{prefix}{escape(m[2])}</{tag}>')

    def statement(m):
        kind, key = m.groups()
        text = kind.title()+' '+index[key]['number']
        return mark(f'<div class="statement" id="{key}" data-for="{key}">'
                    f'<h3><a href="#{key}">{text}</a></h3>')

    owners = iter(k[6:] for k in index if k.startswith('proof-'))

    def proof(m):
        key = next(owners)
        info = index[key]
        head = 'Proof'
        if m[1]:
            head += f' of {info["kind"].title()} <a href="#{key}">{info["number"]}</a>'
        return mark(f'<div class="written" id="proof-{key}" data-for="{key}"><h4>{head}.</h4>')

    def equation(m):
        key, tex = m.groups()
        return mark(f'<div class="equation" id="{key}"><div class="expressions">'
                    f'<div>\\[{escape(tex.strip())}\\]</div></div>'
                    f'<a href="#{key}">({index[key]["number"]})</a></div>')

    def reference(m):
        kind, key = m.groups()
        number = index[key]['number']
        text = '('+number+')' if kind == 'eqref' else number
        return mark(f'<a href="#{key}">{text}</a>', True)

    def citation(m):
        note, keys = m.groups()
        links = ', '.join(f'<a href="#bib-{k}">{list(entries).index(k)+1}</a>'
                          for k in map(str.strip, keys.split(',')))
        # Keep locators in TeX until Pandoc has rendered their math and section signs.
        return '['+mark(links, True)+(', '+note if note else '')+']'

    raw = re.sub(r'\\(section|subsection\*|paragraph)\{([^}]+)\}(?:\\label\{([^}]+)\})?', heading, raw)
    raw = re.sub(rf'\\begin\{{({KINDS})\}}\\label\{{([^}}]+)\}}', statement, raw)
    raw = re.sub(rf'\\end\{{(?:{KINDS})\}}', lambda m: mark('</div><!--statement-->'), raw)
    raw = raw.replace(r'\evidence{central-intervals}', '')
    raw = re.sub(r'\\begin\{proof\}(\[[^]]+\])?', proof, raw)
    raw = re.sub(r'\\end\{proof\}', lambda m: mark('<span class="qed" aria-label="End of proof">□</span></div>'), raw)
    raw = re.sub(r'\\begin\{equation\}\\label\{([^}]+)\}(.*?)\\end\{equation\}', equation, raw, flags=re.S)
    raw = raw.replace(r'\begin{align*}', r'\[\begin{aligned}').replace(r'\end{align*}', r'\end{aligned}\]')
    raw = re.sub(r'\\(ref|eqref)\{([^}]+)\}', reference, raw)
    raw = re.sub(r'\\cite(?:\[([^]]+)\])?\{([^}]+)\}', citation, raw)
    script = 'verification/bound.py'
    if not (ROOT/script).is_file():
        raise ValueError('Missing '+script)
    raw = raw.replace(r'\texttt{verification/bound.py}', mark(
        f'<a href="https://github.com/tavisrudd/skewness-k3/blob/main/{script}"><code>{script}</code></a>', True))
    raw = mark(f'<h1 id="paper-start">{title}</h1><p class="byline">{author} · {date}</p>'
               '<div class="reader-feedback">Experimental reader · '
               '<a href="mailto:tavis@damnsimple.com?subject=Reader%20feedback%20%E2%80%94%20Skewness">'
               'Email feedback</a></div><h4>Abstract</h4>') + abstract + raw
    raw += mark('<h2 id="ai-assistance-disclosure">AI assistance disclosure</h2>'
                f'<p>{escape(disclosure, quote=False)}</p>'
                '<h2 id="references">References</h2><ol class="bibliography">')
    for key, entry in entries.items():
        raw += mark(f'<li id="bib-{key}">')+entry+mark('</li>')
    raw += mark('</ol>')
    result = subprocess.run(['pandoc', '-f', 'latex', '-t', 'html', '--mathjax', '--wrap=none', '--fail-if-warnings'],
                            input=raw, text=True, capture_output=True)
    if result.returncode:
        raise ValueError(result.stderr[:500])
    html = re.sub(r'<p>(SKEWREADER\d+END)</p>', r'\1', result.stdout)
    for token, markup in tags.items():
        if html.count(token) != 1:
            raise ValueError('Missing reader landmark '+markup[:70])
        html = html.replace(token, markup)
    for key in index:
        assert html.count(f'id="{key}"') == 1, key
    assert html.count('href="#bib-') == sum(len(keys.split(',')) for keys in
        re.findall(r'\\cite(?:\[[^]]+\])?\{([^}]+)\}', source))
    assert html.count('href="#') == (len(re.findall(r'\\(?:eqref|ref)\{', source))+
                                     len(TITLES)+html.count('class="equation"')+html.count('href="#bib-'))
    symbols = notation.glossary(index, files=('skewness_symbols.tex',))
    data = json.dumps(symbols, ensure_ascii=False).replace('</', r'<\/')
    return html+f'<script id="notation" type="application/json">{data}</script>'
