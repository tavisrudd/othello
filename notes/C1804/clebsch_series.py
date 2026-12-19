"""Shared TeX reader for the Clebsch series. Check numbering against the PDF."""
import json
import re
import subprocess
from html import escape

import pymupdf
import figure_svg
import notation


KINDS = 'theorem|lemma|proposition|corollary|remark|definition|theoremA|theoremB|theoremC'
# An optional name may hold one level of brackets, as in a citation with a locator.
NAME = r'(?:\[((?:[^\[\]]|\[[^\]]*\])+)\])?'
STATEMENT = (r'\\begin\{('+KINDS+r')\}'+NAME+r'\s*\\label\{([^}]+)\}')
SECTION = r'\\(section|subsection)\*?\{((?:[^{}]|\{[^{}]*\})+)\}(?:\s*\\label\{([^}]+)\})?'


def extract(source, pdf_path):
    labels = {}
    with pymupdf.open(pdf_path) as pdf:
        anchors = pdf.resolve_names()
    appendix = source.find(r'\appendix')
    section = subsection = theorem = letters = 0
    for m in re.finditer(SECTION+'|'+STATEMENT,source):
        kind, name, key = m.groups()[:3] if m[1] else m.groups()[3:]
        if kind == 'section':
            if not key:
                continue
            subsection = theorem = 0
            if 0 <= appendix < m.start():
                letters += 1
                section = chr(64+letters)
            else:
                section += 1
            n = str(section)
            anchor = ('appendix.' if letters else 'section.')+n
        elif kind == 'subsection':
            subsection += 1
            n = f'{section}.{subsection}'
            key = key or 'subsec-'+n
            anchor = 'subsection.'+n
        elif kind in ('theoremA', 'theoremB', 'theoremC'):
            # Unnumbered statements carry a letter. The PDF has no destination, so find the printed heading.
            n = kind[-1]
            with pymupdf.open(pdf_path) as pdf:
                page = next(p.number for p in pdf if p.search_for(f'Theorem {n} ('))
            labels[key] = dict(kind='theorem', number=n, title=name or '', page=page+1)
            continue
        else:
            theorem += 1
            n = f'{section}.{theorem}'
            anchor = 'theorem.'+n
        labels[key] = dict(kind=kind, number=n, title=name or 'The triangle cubic',
                           page=anchors[anchor]['page']+1)
    # Items of a list labelled (I1), (I2), ... are numbered by the PDF's Item destinations, which skip itemize lists.
    ordinal = 0
    for block in re.finditer(r'\\begin\{enumerate\}(?:\[([^\]]*)\])?(.*?)\\end\{enumerate\}',source,re.S):
        prefix = re.fullmatch(r'label=\((\w+)\\arabic\*\)',block[1] or '')
        for n, item in enumerate(block[2].split(r'\item')[1:],1):
            ordinal += 1
            tag = re.match(r'\s*\\label\{([^}]+)\}',item)
            if prefix and tag:
                labels[tag[1]] = dict(kind='item',number=prefix[1]+str(n),page=anchors[f'Item.{ordinal}']['page']+1)
    for i, key in enumerate(re.findall(r'\\label\{(fig:[^}]+)\}',source),1):
        labels[key] = dict(kind='figure',number=str(i),page=anchors[f'figure.{i}']['page']+1)
    for key in re.findall(r'\\tag\{\\\(\*\\\)\}\\label\{([^}]+)\}',source):
        labels[key] = dict(kind='table',number='*')
    # Numbered displays and float tables take their numbers and pages from the PDF's own destinations.
    for i, body in enumerate(re.findall(r'\\begin\{equation\}(.*?)\\end\{equation\}',source,re.S),1):
        for key in re.findall(r'\\label\{([^}]+)\}',body):
            labels[key] = dict(kind='equation',number=str(i),page=anchors[f'equation.{i}']['page']+1)
    for i, body in enumerate(re.findall(r'\\begin\{table\}(.*?)\\end\{table\}',source,re.S),1):
        for key in re.findall(r'\\label\{([^}]+)\}',body):
            labels[key] = dict(kind='table',number=str(i),page=anchors[f'table.{i}']['page']+1)
    missing = set(re.findall(r"\\label\{([^}]+)\}",source)) - labels.keys()
    assert not missing, missing
    return labels


PROGRAMME = {'I': 'clebsch-rigidity', 'II': 'clebsch-factorization', 'III': 'clebsch-passages',
             'IV': 'q13-passant-code', 'V': 'chordal-conference-reconstruction',
             'VI': 'icosahedral-cubic-pencil'}


# The series coda has an unnumbered heading, so symbol maps name it by its anchor.
CODA = 'clebsch-rigidity-from-sparse-shadows'


def programme(pdf_path, info):
    """Draw the printed map of the six papers, with each box linked to its paper."""
    with pymupdf.open(pdf_path) as pdf:
        top, bottom = figure_svg.region(pdf, info['page'], f'Figure {info["number"]}')
        frames = figure_svg.boxes(pdf, info['page'], top, bottom, PROGRAMME)
        return figure_svg.inline(pdf, info['page'], top, bottom, 'programme-map',
            'Six papers around the six points with the action of A5. Each spoke names the member of the cubic pencil that the paper meets.',
            [(frames[n], f'paper/{route}/', f'Paper {n}') for n, route in PROGRAMME.items()])


def verse(html):
    """Set the six lines as printed, each linked to its paper's page on the site."""
    head, coda = html.split(f'<h2 id="{CODA}">')
    start = coda.index('<table')
    end = coda.index('</table>')
    # The PDF links each line to its repository; the site links it to the paper page.
    table = re.sub(r'</?a\b[^>]*>','',coda[start:end])
    for n, route in PROGRAMME.items():
        table, count = re.subn(
            rf'(<tr>\s*<td[^>]*>)<span>{n}</span>(</td>\s*<td[^>]*>)(.*?)(</td>)',
            lambda m: (f'{m[1]}<span>{n}</span>{m[2]}'
                       f'<a href="paper/{route}/" title="Paper {n}">{m[3]}</a>{m[4]}'),
            table,flags=re.S)
        assert count == 1, n
    table = table.replace('<table','<table class="series-verse"',1)
    return head+f'<h2 id="{CODA}">'+coda[:start]+table+coda[end:]


def article(dest, main, source, labels, *, feedback, symbol_file, counts, own_papers,
            pdf_path, diagrams=None, elsewhere=False):
    title = re.sub(r'\\\\\s*', ' ', re.search(r'\\title\{(.*?)\}', main, re.S)[1])
    title = re.sub(r'\$(.*?)\$', r'\\(\1\\)', title)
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
        tail = ', '+note.replace(r'\S','§').replace('~',' ').replace('--','–').replace('``','“').replace("''",'”') if note else ''
        links = [f'<a href="#bib-{k}">{bib.index(k)+1}</a>' for k in map(str.strip,keys.split(','))]
        return mark('['+', '.join(links)+escape(tail)+']', False)

    def section(m):
        kind, name, key = m.groups()
        if kind == 'subsection':
            key = key or next(subsections)
        name = re.sub(r'\\(ref)\{([^}]+)\}',ref,name.replace('~','\u00a0').replace('--','–'))
        if key:
            name = labels[key]['number']+' '+name
        else:
            key = name.lower().replace(':','').replace(' ','-')
        level = 4 if kind=='subsection' else 2
        return mark(f'<h{level} id="{key}">{name}</h{level}>')

    subsections = iter(k for k in labels if k.startswith('subsec-'))
    previous = None
    proofs = {}

    def statement(m):
        nonlocal previous
        kind, name, key, body = m.groups()
        if kind == 'proof':
            target = re.match(r'Proof of Theorem~\\ref\{([^}]+)\}', name or '')
            key = target[1] if target else previous
            assert key in labels
            part = re.search(r'\\textup\{(\(\w\))\}',name or '')
            suffix = '-'+part[1][1] if key in proofs else ''
            proofs.setdefault(key,[]).append(part[1] if part else '')
            heading = (name or 'Proof').replace('~',' ')
            heading = re.sub(r'\\textup\{([^}]+)\}',r'\1',heading)
            heading = re.sub(r'\\(ref)\{([^}]+)\}',ref,heading)
            part_tag = f' data-part="{part[1]}"' if part else ''
            opening = f'<div class="written"{part_tag} id="proof-{key}{suffix}" data-for="{key}"><h4>{heading}.</h4>'
            closing = '<span class="qed" aria-label="End of proof">□</span></div>'
        else:
            previous = key
            # A name may carry a citation with its locator or a reference, set as in the other headings.
            name = re.sub(r'\\cite(?:\[([^]]+)\])?\{([^}]+)\}',cite,name or '')
            name = re.sub(r'\\(ref)\{([^}]+)\}',ref,name)
            if name.startswith('{') and name.endswith('}'):
                name = name[1:-1]
            heading_text = escape(name.replace('~','\u00a0')).replace('--','–').replace('$A_5$',r'\(A_5\)')
            head = f'{"theorem" if kind.startswith("theorem") else kind}'.title()+f' {labels[key]["number"]}'
            opening = (f'<div class="statement" id="{key}" data-for="{key}"><h3>'
                       f'<a href="#{key}">{head}</a> {heading_text}</h3>')
            closing = '</div>'
        return mark(opening)+body+mark(closing)

    def figure(m):
        body, caption = m[1].split(r'\caption{')
        caption = caption.split(r'\label')[0].strip().removesuffix('}')
        key = re.search(r'\\label\{([^}]+)\}',m[1])[1]
        number = labels[key]['number']
        content = programme(pdf_path, labels[key]) if key in ('fig:programme-map','fig:programme') else diagrams[key](body)
        return (mark(f'<figure id="{key}">{content}<figcaption>Figure {number}.')
                +caption+mark('</figcaption></figure>'))

    def table(m):
        before, caption = m[1].split(r'\caption{')
        key = re.search(r'\\label\{([^}]+)\}',m[1])[1]
        if r'\begin{tabular}' in caption:
            # The caption stands above the table, as in booktabs style. Keep that order.
            caption, after = caption.split(r'\label{'+key+'}')
            caption = caption.strip().removesuffix('}')
            body = re.sub(r'\\(?:centering|footnotesize)\b','',before+after)
            return (mark(f'<figure class="table" id="{key}"><figcaption class="above">Table {labels[key]["number"]}.')
                    +caption+mark('</figcaption>')+body+mark('</figure>'))
        body = before
        caption = caption.split(r'\label')[0].strip().removesuffix('}')
        body = re.sub(r'\\(?:centering|footnotesize)\b','',body)
        return (mark(f'<figure class="table" id="{key}">')+body
                +mark(f'<figcaption>Table {labels[key]["number"]}.')+caption+mark('</figcaption></figure>'))

    def equation(m):
        body = re.sub(r'\\label\{[^}]+\}','',m[1]).strip()
        key = re.search(r'\\label\{([^}]+)\}',m[1])[1]
        return mark(f'<div class="equation" id="{key}"><div class="expressions"><div>'
                    +r'\['+escape(body)+r'\]'+f'</div></div><a href="#{key}">({labels[key]["number"]})</a></div>')

    def labelled(m):
        # Lists that name their own labels: (1), (i), 1. and the items (I1), (I2) that other passages cite.
        option = m[1]
        marks = re.fullmatch(r'label=\\textup\{\(\\(\w+)\*\)\}', option)
        style = dict(roman='i',arabic='1',alph='a')[marks[1]] if marks else None
        if option == r'label=\arabic*.':
            style = '1'
        items = m[2].split(r'\item')[1:]
        if style:
            return mark(f'<ol type="{style}">')+''.join(mark('<li>')+t+mark('</li>') for t in items)+mark('</ol>')
        assert re.fullmatch(r'label=\(\w+\\arabic\*\)', option), option
        out = mark('<ol class="imports">')
        for t in items:
            tag = re.match(r'\s*\\label\{([^}]+)\}', t)
            assert tag, t[:40]
            out += mark(f'<li id="{tag[1]}">')+t[tag.end():]+mark('</li>')
        return out+mark('</ol>')

    def listing(m):
        fmt = m[1] or 'arabic'
        style = dict(roman='i',arabic='1',alph='a')[fmt]
        items = m[2].split(r'\item')[1:]
        return mark(f'<ol type="{style}">')+''.join(mark('<li>')+s+mark('</li>') for s in items)+mark('</ol>')

    raw = source.split(r'\begin{thebibliography}')[0].replace(r'\appendix','')
    raw = re.sub(r'\\begin\{figure\}(?:\[[^\]]*\])?(.*?)\\end\{figure\}',figure,raw,flags=re.S)
    raw = re.sub(r'\\begin\{table\}(?:\[[^]]*\])?(.*?)\\end\{table\}',table,raw,flags=re.S)
    raw = raw.split(r'\bibliographystyle')[0]
    raw = raw.replace(r"\small\path",r"\path")
    raw = re.sub(r'\\path\{([^}]+)\}',lambda m:mark('<code>'+escape(m[1])+'</code>',False),raw)
    raw = re.sub(r'\\paragraph\{([^}]+)\}',r'\\textbf{\1} ',raw)
    # TeX ignores spaces in these products. Separate adjacent matrix symbols
    # so the reader can identify the diagonal matrix independently.
    raw = raw.replace('PD_x','P D_x').replace("VD_xV'", "V D_x V'")
    raw = re.sub(SECTION,section,raw)
    raw = re.sub(r'\\begin\{('+KINDS+r'|proof)\}'+NAME+
                 r'(?:\s*\\label\{([^}]+)\})?(.*?)\\end\{\1\}',statement,raw,flags=re.S)
    raw = re.sub(r'\\begin\{equation\}(.*?)\\end\{equation\}',equation,raw,flags=re.S)
    # A scope may hold another, so the innermost are set first.
    innermost = re.compile(r'\\begin\{scope\}\{([^}]+)\}((?:(?!\\begin\{scope\}).)*?)\\end\{scope\}', re.S)
    while innermost.search(raw):
        raw = innermost.sub(lambda m: mark(f'<div id="{m[1]}">')+m[2]+mark('</div>'),raw)
    raw = re.sub(r'\\\[(\s*\\begin\{array\}(?:(?!\\\]).)*?)\\tag\{\\\(\*\\\)\}\\label\{([^}]+)\}\s*\\\]',
                 lambda m:mark(f'<div id="{m[2]}">')+r'\['+m[1]+r'\tag{*}\]'+mark('</div>'),raw,flags=re.S)
    raw = re.sub(r'\\(eqref|ref)\{([^}]+)\}',ref,raw)
    raw = re.sub(r'\\cite(?:\[([^]]+)\])?\{([^}]+)\}',cite,raw)
    raw = re.sub(r'\\begin\{enumerate\}\[(?:label=\\textup\{\(\\(\w+)\*\)\},)?leftmargin=(?:2\.4em|\*)\]'
                 r'(.*?)\\end\{enumerate\}',listing,raw,flags=re.S)
    raw = re.sub(r'\\begin\{enumerate\}\[(label=[^\]]*)\](.*?)\\end\{enumerate\}',labelled,raw,flags=re.S)
    raw = raw.replace(r'\small\ttfamily','').replace(r'@{\hskip 1.4em}','').replace('@{}','')
    # A plain enumerate is numbered by pandoc as printed. Options are handled above.
    assert not re.search(r'\\begin\{enumerate\}\[',raw)
    raw = mark(
        f'<h1 id="paper-start">{escape(title)}</h1><p class="byline">{author} · {date}</p>'
        '<div class="reader-feedback">Experimental reader · '
        f'<a href="mailto:tavis@damnsimple.com?subject=Reader%20feedback%20%E2%80%94%20{feedback}">'
        'Email feedback</a></div><h4>Abstract</h4>'
    )+abstract+raw
    source = re.sub(r'\\(?:begingroup|raggedright|endgroup)\b','',source)
    raw += mark('<h2 id="references">References</h2><ol class="bibliography">')
    for key, entry in re.findall(r'\\bibitem\{([^}]+)\}(.*?)(?=\\bibitem|\\end\{thebibliography\})',source,re.S):
        raw += mark(f'<li id="bib-{key}">')+entry.replace(r"\newblock"," ")+mark('</li>')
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
    assert html.count('class="statement"') == counts[0]
    assert html.count('class="written"') == counts[1]
    assert all(html.count(f'id="{key}"')==1 for key in labels)
    disclosure = source.split(r'\section*{AI assistance disclosure}')[1].split(r'\begin{thebibliography}')[0].split(r'\bibliographystyle')[0].strip()
    html = re.sub(r'(<h2 id="ai-assistance-disclosure">.*?</h2>\s*)<p>.*?</p>',
                  lambda m: m[1]+'<p>'+escape(disclosure,quote=False)+'</p>', html, flags=re.S)
    assert escape(disclosure,quote=False) in html
    assert html.count('<table') == source.count(r'\begin{tabular}')
    if f'id="{CODA}"' in html:
        html = verse(html)
    assert html.count('<li id="bib-') == len(bib)
    assert html.count('href="#bib-') == sum(len(keys.split(',')) for keys in
        re.findall(r'\\cite(?:\[[^]]+\])?\{([^}]+)\}',source))
    for key, info in labels.items():
        refs = len(re.findall(r'\\(?:eqref|ref)\{' + re.escape(key) + r'\}',source))
        self_link = info['kind'] in KINDS.split('|') or info['kind'] == 'equation'
        assert html.count(f'href="#{key}"') == refs + self_link, key
    scopes = dict(labels)
    if 'id="references"' in html:
        scopes['references'] = dict(kind='references',number='')
    if f'id="{CODA}"' in html:
        scopes[CODA] = dict(kind='series coda',number='')
    symbols = json.dumps(notation.glossary(scopes,files=(symbol_file,)),ensure_ascii=False).replace('</',r'<\/')
    html = re.sub(r'doi:(10\.[^\s<>]+)\.(?=</p>)',r'<a href="https://doi.org/\1">doi:\1</a>.',html)
    html = re.sub(r'arXiv:(\d{4}\.\d+(?:v\d+)?)',r'<a href="https://arxiv.org/abs/\1">arXiv:\1</a>',html)
    routes = [f'paper/{alias}/' for alias in PROGRAMME.values()]
    pages = {route:(dest.parents[2]/route/'index.html').read_text() for route in routes}
    assert len(pages)==6

    linked = 0

    def local_title(m):
        nonlocal linked
        routes = [path for path, page in pages.items() if m[2] in page]
        if not routes and elsewhere:
            # Another paper of the author that is not in the series has no page of its own to link.
            return m[0]
        route, = routes
        linked += 1
        return m[0].replace(m[1],f'<a href="{route}">{m[1]}</a>',1)

    html = re.sub(r'T\. Rudd, (.*?), preprint \(2026\), <a href="(https://doi.org/[^"]+)"',
                          local_title,html)
    assert linked==own_papers
    return html + f'<script id="notation" type="application/json">{symbols}</script>'
