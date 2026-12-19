"""Render the split-square manuscript and its separate proof from the local draft."""
from html import escape
import json
import re
import subprocess

import barrier_preflight
import notation

ROOT = barrier_preflight.ROOT
PDF = ROOT / 'main.pdf'

UNLABELLED = {
    'The barrier to synchrony': 'sec:barrier',
    'What skewness measures': 'sec:skewness',
    'The four passes as nodes of the Segre cubic': 'sec:appendix',
}
PARTS = {
    'What earlier results tell us about the barrier.': 'part:earlier',
    'An escape path and an orbit.': 'part:orbit',
    'The cubic term on a general network.': 'part:general',
    'Constants.': 'part:constants',
    'Rotations and breathing.': 'part:rotations',
    'How splitting changes the stiffnesses.': 'part:stiffness',
    'A lower bound for every escape path.': 'part:lower',
    'Where nearly optimal paths must pass.': 'part:contact',
    'A path attaining the leading cost.': 'part:path',
    'Continuation to synchrony.': 'part:continuation',
    'The sign of the energy change.': 'part:sign',
    'Why there are four passes.': 'part:passes',
    'The critical surface.': 'part:surface',
    'What the four signs determine in a conference network.': 'part:conference',
}


# Retain the Segre paragraph permalink now that it opens Appendix A.
SEGRE = 'One can see the four points inside the Segre cubic'
snapshot = barrier_preflight.snapshot


def labels(files=None):
    if files is None:
        files = snapshot()
    inventory = barrier_preflight.inspect(files)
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
            number, heading = title.split(' ', 1)
            key = UNLABELLED[heading]
        elif kind == 'paragraph':
            key, number = PARTS[title], ''
        elif kind == 'proof':
            key, number = 'proof-'+item['proof'], ''
        else:
            continue
        if key in index:
            raise ValueError(f'Duplicate landmark {key}')
        index[key] = dict(item, kind=kind, number=number)
        if key == 'sec:appendix':
            index['part:segre'] = dict(kind='paragraph', number='', page=item['page'],
                                       title='The Segre cubic')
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
        key = m[2] or UNLABELLED[m[1]]
        heading = 'Appendix A' if key == 'sec:appendix' else index[key]['number']
        return mark(f'<h2 id="{key}">{heading} {escape(m[1])}</h2>')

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

    raw = raw.replace(r'\appendix', '')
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
            slug = {'skew': 'skewness-k3', 'noise': 'conference-noise-metastability'}[key]
            page = dest.parents[2]/'paper'/slug/'index.html'
            doi = re.search(r'\\href\{(https://doi.org/[^}]+)\}',entry)[1]
            # The landing page lists the concept and first deposit only.
            # Keep the manuscript's version-specific DOI on the Zenodo link.
            landing_doi = doi
            if key == 'noise' and doi == 'https://doi.org/10.5281/zenodo.25256487':
                landing_doi = 'https://doi.org/10.5281/zenodo.24986561'
            if landing_doi not in page.read_text():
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
    html = html.replace('<p>'+SEGRE, '<p id="part:segre">'+SEGRE)
    # Braces keep the edge index a single TeX atom when the reader tags it.
    html = html.replace(r'\sum_e', r'\sum_{e}')
    for key in index:
        assert html.count(f'id="{key}"')==1,key
    assert html.count('href="#bib-') == sum(len(keys.split(',')) for keys in
        re.findall(r'\\cite(?:\[[^]]+\])?\{([^}]+)\}',main))
    assert html.count('href="#') == len(re.findall(r'\\(?:eqref|ref)\{',main))+3+html.count('href="#bib-')
    symbols = notation.glossary(index,files=(ROOT / 'notation/symbols.tex',))
    data = json.dumps(symbols,ensure_ascii=False).replace('</',r'<\/')
    return html+f'<script id="notation" type="application/json">{data}</script>'
