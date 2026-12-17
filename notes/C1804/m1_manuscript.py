"""Render cubic-stabilization-m1 from its released TeX without compiling it."""
import json
import re
import subprocess
from html import escape
from pathlib import Path

import notation
from manuscript import link_local_paper

ROOT = Path.home() / 'src/math-papers/cubic-stabilization-m1'
KINDS = {'lem':'lemma', 'thm':'theorem', 'prop':'proposition', 'cor':'corollary',
         'eq':'equation', 'subsec':'subsection', 'part':'part', 'sec':'section'}


def extract(source):
    """Mirror the shared theorem counter, independent equation and appendix resets."""
    labels = {}
    sec = 0
    appendix = False
    for match in re.finditer(r'\\(appendix|section\{|subsection\{|label\{([^}]+)\})', source):
        token, key = match.groups()
        if token == 'appendix':
            appendix = True
            sec = 0
        elif token == 'section{':
            sec += 1
            number = chr(64+sec) if appendix else str(sec)
            counters = dict(thm=0, eq=0, subsec=0)
        elif token == 'subsection{':
            counters['subsec'] += 1
        else:
            prefix = key.split(':')[0]
            kind = KINDS[prefix]
            if prefix == 'part':
                n = {'part:numerical':'I', 'part:hodge':'II'}[key]
            elif prefix == 'sec':
                n = number
                if appendix:
                    kind = 'appendix'
            else:
                group = prefix if prefix in ('eq','subsec') else 'thm'
                if group != 'subsec':
                    counters[group] += 1
                n = f'{number}.{counters[group]}'
            assert key not in labels
            labels[key] = dict(kind=kind, number=n)
    for key, ref in list(labels.items()):
        if ref['kind'] in ('theorem','lemma','proposition','corollary'):
            labels['proof-'+key] = dict(kind='proof of '+ref['kind'], number=ref['number'])
    return labels


def source_text():
    main = (ROOT/'cubic_stabilization_m1.tex').read_text()
    source = re.sub(r'\\input\{(sections/[^}]+)\}', lambda m:(ROOT/(m[1]+'.tex')).read_text(),
                    main.split(r'\end{abstract}')[1])
    for name, key in [('Introduction','sec:introduction'),
                      ('An independent split-basis cubic calculation','sec:split-basis')]:
        heading = r'\section{' + name + '}'
        source = source.replace(heading, heading+r'\label{'+key+'}')
    return main, source


def article(dest):
    main, source = source_text()
    # KaTeX supports the embedding arrow but not TeX's component glyphs.
    source = source.replace(r'\lhook\joinrel\longrightarrow', r'\hookrightarrow')
    labels = extract(source)
    title = re.search(r'\\title\{(.*?)\}', main, re.S)[1].replace('\\\\\n', ' ')
    author = re.search(r'\\author\{(.*?)\}', main)[1]
    date = re.search(r'\\date\{(.*?)\}', main)[1]
    abstract = main.split(r'\begin{abstract}')[1].split(r'\end{abstract}')[0]
    bib = re.findall(r'^\\bibitem\{([^}]+)\}', source, re.M)
    markup = []

    def mark(html, block=True):
        markup.append(html)
        tag = f'READERTAG{len(markup)}END'
        return '\n\n'+tag+'\n\n' if block else tag

    def ref(m):
        kind, key = m.groups()
        n = labels[key]['number']
        text = f'({n})' if kind == 'eqref' else n
        return mark(f'<a href="#{key}">{text}</a>', False)

    def cite(m):
        note, keys = m.groups()
        tail = ', '+note.replace('~',' ').replace('--','–') if note else ''
        links = [f'<a href="#bib-{k}">{bib.index(k)+1}</a>' for k in map(str.strip,keys.split(','))]
        return mark('['+', '.join(links)+escape(tail)+']', False)

    section_number = None
    subsection = 0

    def section(m):
        nonlocal section_number, subsection
        kind, name, key = m.groups()
        if kind == 'subsection':
            subsection += 1
            n = f'{section_number}.{subsection}'
            key = key or 'subsec-'+n
            return mark(f'<h4 id="{key}">{n} {name}</h4>')
        if key:
            n = labels[key]['number']
            if kind == 'part':
                return mark(f'<h4 id="{key}">Part {n} {name}</h4>')
            section_number, subsection = n, 0
            name = n+' '+name
        else:
            key = name.lower().replace(' ','-')
        return mark(f'<h2 id="{key}">{name}</h2>')

    def equation(text):
        match = re.search(r'\\label\{([^}]+)\}', text)
        key = match[1]
        tex = text.replace(match[0],'').strip()
        n = labels[key]['number']
        spans = f'<div>\\[{escape(tex)}\\]</div>'
        return mark(f'<div class="equation" id="{key}"><div class="expressions">{spans}</div>'
                    f'<a href="#{key}">({n})</a></div>')
    proofs = set()
    previous = None

    def statement(m):
        nonlocal previous
        kind, name, key, body = m.groups()
        if kind == 'proof':
            override = re.search(r'\\proves\{([^}]+)\}',body)
            key = override[1] if override else previous
            assert key and key not in proofs, key
            proofs.add(key)
            head = name or 'Proof'
            opening = f'<div class="written" id="proof-{key}" data-for="{key}"><h4>{head.replace("~"," ")}.</h4>'
            closing = '<span class="qed" aria-label="End of proof">□</span></div>'
        else:
            previous = key
            head = f'{kind.title()} {labels[key]["number"]}'
            opening = (f'<div class="statement" id="{key}" data-for="{key}"><h3>'
                       f'<a href="#{key}">{head}</a> {name}</h3>')
            closing = '</div>'
        return mark(opening)+body+mark(closing)

    raw = source.split(r'\begin{thebibliography}')[0].replace(r'\appendix','')
    raw = re.sub(r'\\Needspace\{[^}]+\}|\\footnotesize', '', raw)
    raw = re.sub(r'\\(?:uses|imports|coverage|evidence|lean)\{[^}]*\}%?', '', raw)
    raw = re.sub(r'\\(eqref|ref)\{([^}]+)\}',ref,raw)
    raw = re.sub(r'\\cite(?:\[([^]]+)\])?\{([^}]+)\}',cite,raw)
    raw = re.sub(r'\\(part|section|subsection)\*?\{([^}]+)\}(?:\s*\\label\{([^}]+)\})?', section, raw)
    raw = re.sub(r'\\begin\{(lemma|proposition|theorem|corollary|proof)\}(?:\[([^]]+)\])?'
                 r'(?:\s*\\label\{([^}]+)\})?%?(.*?)\\end\{\1\}',statement,raw,flags=re.S)
    assert proofs == {k for k,v in labels.items() if v['kind'] in ('theorem','lemma','proposition','corollary')}
    raw = re.sub(r'\\proves\{[^}]*\}%?', '', raw)
    raw = re.sub(r'\\begin\{equation\}(.*?)\\end\{equation\}',lambda m:equation(m[1]),raw,flags=re.S)
    raw = re.sub(r'\\paragraph\{([^}]+)\}',r'\\textbf{\1} ',raw)
    raw = mark(
        f'<h1 id="paper-start">{escape(title)}</h1><p class="byline">{author} · {date}</p>'
        '<div class="reader-feedback">Experimental reader · '
        '<a href="mailto:tavis@damnsimple.com?subject=Reader%20feedback%20%E2%80%94%20One-Stabilization">'
        'Email feedback</a></div><h4>Abstract</h4>'
    )+abstract+raw
    source = re.sub(r'\\(?:begingroup|raggedright|endgroup)\b','',source)
    raw += mark('<h2 id="references">References</h2><ol class="bibliography">')
    for key, entry in re.findall(r'\\bibitem\{([^}]+)\}(.*?)(?=\\bibitem|\\end\{thebibliography\})',source,re.S):
        raw += mark(f'<li id="bib-{key}">')+entry+mark('</li>')
    raw += mark('</ol>')
    converted = subprocess.run(['pandoc','-f','latex','-t','html','--mathjax','--wrap=none','--fail-if-warnings'],
                               input=raw, text=True, capture_output=True)
    if converted.returncode:
        raise ValueError(converted.stderr[:500])
    html = re.sub(r'<p>(READERTAG\d+END)</p>', r'\1', converted.stdout)
    # Some headings contain a cross-reference, so expand in reverse order.
    for i, block in reversed(list(enumerate(markup,1))):
        token = f'READERTAG{i}END'
        if html.count(token)!=1:
            raise ValueError(f'Lost marker {token} for {block[:90]}')
        html = html.replace(token,block)
    assert all(html.count(f'id="{key}"')==1 for key in labels)
    disclosure = source.split(r'\section*{AI assistance disclosure}')[1].split(r'\footnotesize')[0].strip()
    html = re.sub(r'(<h2 id="ai-assistance-disclosure">.*?</h2>\s*)<p>.*?</p>',
                  lambda m: m[1]+'<p>'+escape(disclosure,quote=False)+'</p>', html, flags=re.S)
    assert escape(disclosure,quote=False) in html
    assert html.count('<table') == source.count(r'\begin{tabular}')
    assert html.count('<li id="bib-') == len(bib)
    assert html.count('href="#bib-') == sum(len(keys.split(',')) for keys in
        re.findall(r'\\cite(?:\[[^]]+\])?\{([^}]+)\}',source))
    for key, info in labels.items():
        refs = len(re.findall(r'\\(?:eqref|ref)\{' + re.escape(key) + r'\}',source))
        self_link = info['kind'] in ('equation','lemma','theorem','proposition','corollary')
        assert html.count(f'href="#{key}"') == refs + self_link, key
    symbols = json.dumps(notation.glossary(labels,files=('m1_symbols.tex','m1_numeric.tex','m1_fano.tex','m1_appendices.tex','m1_shared.tex')),ensure_ascii=False).replace('</',r'<\/')
    html = re.sub(r'<li id="bib-[^"]+">.*?</li>', lambda m: link_local_paper(m,dest.parents[2]), html, flags=re.S)
    return html + f'<script id="notation" type="application/json">{symbols}</script>'
