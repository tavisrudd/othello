"""Render the split-square manuscript and its separate proof from the paper mirror."""
from html import escape
import json
from pathlib import Path
import re
import subprocess

import barrier_preflight
import notation

ROOT = Path.home() / 'src/math-papers/kuramoto-split-square-barrier'
PDF = ROOT / 'main.pdf'

PARTS = {
    'Constants.': 'part:constants',
    'Rotations and breathing.': 'part:rotations',
    'How splitting changes the stiffnesses.': 'part:stiffness',
    'A lower bound for every escape path.': 'part:lower',
    'A path attaining the leading cost.': 'part:path',
    'Continuation to synchrony.': 'part:continuation',
}


def snapshot():
    return {name: (ROOT/name).read_bytes() for name in barrier_preflight.FILES}


def labels(files=None):
    inventory = barrier_preflight.inspect(files if files is not None else snapshot())
    if inventory['errors']:
        raise ValueError(inventory['errors'][:5])
    index = {}
    for item in inventory['landmarks']:
        kind, title = item['kind'], item['title']
        if 'label' in item:
            key = item['label']
            number = item['destination'].split('.')[-1]
            if kind == 'align':
                kind = 'equation'
        elif kind == 'section':
            key, number = 'sec:barrier', '1'
        elif kind == 'paragraph':
            key, number = PARTS[title], ''
        elif kind == 'proof':
            key, number = 'proof-'+item['proof'], ''
        else:
            continue
        if key in index:
            raise ValueError(f'Duplicate landmark {key}')
        index[key] = dict(item, kind=kind, number=number)
    return index


def article(dest):
    files = snapshot()
    index = labels(files)
    main = files['main.tex'].decode()
    title, author, date = [re.search(r'\\'+field+r'\{([^}]+)\}', main)[1].replace(r'\\',' ')
                           for field in ('title','author','date')]
    disclosure = files['disclosure.tex'].decode().split(r'\section*{AI assistance disclosure}')[1].strip()
    abstract, body = main.split(r'\begin{abstract}')[1].split(r'\end{abstract}')
    raw, references = body.split(r'\input{disclosure}')
    entries = dict(re.findall(r'\\bibitem\{([^}]+)\}(.*?)(?=\\bibitem|\\end\{thebibliography\})',
                              references,re.S))
    markup = {}

    def mark(text, inline=False):
        token = f'BARRIERTAG{len(markup)}END'
        markup[token] = text
        return token if inline else '\n\n'+token+'\n\n'

    def section(m):
        key = m[2] or 'sec:barrier'
        return mark(f'<h2 id="{key}">{index[key]["number"]} {escape(m[1])}</h2>')

    def equation(m):
        label = re.search(r'\\label\{([^}]+)\}',m[2])
        key = label[1]
        tex = m[2].replace(label[0],'').strip()
        if m[1]=='align':
            # The remainder estimate continues the preceding numbered line.
            tex = r'\begin{aligned}' + tex.replace(r'\nonumber','') + r'\end{aligned}'
        return mark(f'<div class="equation" id="{key}"><div class="expressions">'
                    f'<div>\\[{escape(tex)}\\]</div></div><a href="#{key}">({index[key]["number"]})</a></div>')

    def ref(m):
        kind, key = m.groups()
        n = index[key]['number']
        text = '('+n+')' if kind=='eqref' else n
        return mark(f'<a href="#{key}">{text}</a>',True)

    def cite(m):
        note, keys = m.groups()
        suffix = ', '+escape(note.replace('~',' ').replace('--','–')) if note else ''
        links = [f'<a href="#bib-{k}">{list(entries).index(k)+1}</a>' for k in map(str.strip,keys.split(','))]
        return mark('['+', '.join(links)+suffix+']',True)

    raw = re.sub(r'\\section\{([^}]+)\}(?:\\label\{([^}]+)\})?',section,raw)
    raw = re.sub(r'\\paragraph\{([^}]+)\}',lambda m:mark(f'<h4 id="{PARTS[m[1]]}">{escape(m[1])}</h4>'),raw)
    raw = re.sub(r'\\begin\{(equation|align)\}(.*?)\\end\{\1\}',equation,raw,flags=re.S)
    raw = raw.replace(r'\begin{align*}',r'\[\begin{aligned}').replace(r'\end{align*}',r'\end{aligned}\]')
    raw = raw.replace(r'\begin{theorem}\label{thm:barrier}',mark(
        '<div class="statement" id="thm:barrier" data-for="thm:barrier">'
        '<h3><a href="#thm:barrier">Theorem 1</a></h3>')).replace(r'\end{theorem}',mark('</div>'))
    raw = raw.replace(r'\begin{proof}[Proof of Theorem~\ref{thm:barrier}]',mark(
        '<div class="written" id="proof-thm:barrier" data-for="thm:barrier">'
        '<h4>Proof of Theorem <a href="#thm:barrier">1</a>.</h4>'))
    raw = raw.replace(r'\end{proof}',mark('<span class="qed" aria-label="End of proof">□</span></div>'))
    raw = re.sub(r'\\(eqref|ref)\{([^}]+)\}',ref,raw)
    raw = re.sub(r'\\cite(?:\[([^]]+)\])?\{([^}]+)\}',cite,raw)
    raw = mark(f'<h1 id="paper-start">{escape(title)}</h1><p class="byline">{author} · {date}</p>'
               '<div class="reader-feedback">Experimental reader · '
               '<a href="mailto:tavis@damnsimple.com?subject=Reader%20feedback%20%E2%80%94%20Split-square">'
               'Email feedback</a></div><h4>Abstract</h4>') + abstract + raw
    raw += mark('<h2 id="ai-assistance-disclosure">AI assistance disclosure</h2>'
                f'<p>{escape(disclosure,quote=False)}</p>'
                '<h2 id="references">References</h2><ol class="bibliography">')
    for key, entry in entries.items():
        if key in ('skew','noise'):
            name = entry.split('T. Rudd, ')[1].split(',\n')[0]
            slug = re.sub('[^a-z0-9]+','-',name.lower()).strip('-')
            page = dest.parents[2]/'paper'/slug/'index.html'
            doi = re.search(r'\\href\{(https://doi.org/[^}]+)\}',entry)[1]
            if doi not in page.read_text():
                raise ValueError(f'Check citation {key} against {slug}')
            entry = entry.replace(name,mark(f'<a href="paper/{slug}/">{escape(name)}</a>',True))
        raw += mark(f'<li id="bib-{key}">')+entry+mark('</li>')
    raw += mark('</ol>')
    result = subprocess.run(['pandoc','-f','latex','-t','html','--mathjax','--wrap=none','--fail-if-warnings'],
                            input=raw,text=True,capture_output=True)
    if result.returncode:
        raise ValueError(result.stderr[:500])
    html = re.sub(r'<p>(BARRIERTAG\d+END)</p>',r'\1',result.stdout)
    for token,block in markup.items():
        if html.count(token)!=1:
            raise ValueError(f'Lost {token} for {block[:80]}')
        html = html.replace(token,block)
    html = html.replace('<h4 id="part:continuation"', '<h4 data-for="part:continuation" id="part:continuation"')
    for key in index:
        assert html.count(f'id="{key}"')==1,key
    assert html.count('href="#bib-') == sum(len(keys.split(',')) for keys in
        re.findall(r'\\cite(?:\[[^]]+\])?\{([^}]+)\}',main))
    assert html.count('href="#') == len(re.findall(r'\\(?:eqref|ref)\{',main))+3+html.count('href="#bib-')
    symbols = notation.glossary(index,files=('barrier_symbols.tex',))
    data = json.dumps(symbols,ensure_ascii=False).replace('</',r'<\/')
    return html+f'<script id="notation" type="application/json">{data}</script>'
