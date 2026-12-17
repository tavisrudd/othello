"""Read the released ame-lu manuscript, alpha bibliography and PDF diagrams."""
import json
import os
import re
import subprocess
import tempfile
from html import escape
from pathlib import Path

import pymupdf
import notation
from manuscript import link_local_paper

ROOT = Path.home() / 'src/math-papers/ame-lu'
PDF = ROOT / 'ame-lu.pdf'
KINDS = ('lemma','proposition','corollary','theorem','remark')


def source_text():
    main = (ROOT/'main.tex').read_text()
    source = main.split(r'\end{abstract}')[1]
    # The introduction and the atlas contain further inputs.
    def expand(m):
        text = (ROOT/(m[1]+'.tex')).read_text()
        for word in ('One', 'Two', 'Four'):
            command = r'\AMEFigure'+word
            expansion = main.split(r'\ifdefined\AMEHideFigure'+word+r'\else',1)[1].split(r'\fi',1)[0]
            text = text.replace(command,expansion)
        return re.sub(pattern,expand,text)
    pattern = r'\\input\{((?:sections|frontmatter|figures)/[^}]+)\}'
    source = re.sub(pattern,expand,source)
    source = source.replace(r'\section{Introduction}',r'\section{Introduction}\label{sec:introduction}')
    return main, source


def paired(source):
    # The delayed proofs cite the claimed result in their heading. Associate
    # these before replacing the references with HTML.
    previous = None
    for match in re.finditer(r'\\begin\{(theorem|lemma|proposition|corollary|remark|proof)\}'
                             r'(?:\[([^]]+)\])?\s*(?:\\label\{([^}]+)\})?',source):
        kind,title,key = match.groups()
        if kind == 'proof':
            yield re.search(r'\\ref\{([^}]+)\}',title)[1] if title else previous
        else:
            previous = key


def extract(source):
    """Use the shared theorem counter, section-local equations and global floats."""
    labels = {}
    sec = figure = table = 0
    appendix = False
    for match in re.finditer(r'\\(appendix|section\{|subsection\{|begin\{(theorem|lemma|proposition|corollary|remark)\}|label\{([^}]+)\})', source):
        tag, statement, key = match.groups()
        if tag == 'appendix':
            appendix, sec = True, 0
        elif tag == 'section{':
            sec += 1
            section = chr(64+sec) if appendix else str(sec)
            counter = subsection = equation = 0
        elif tag == 'subsection{':
            subsection += 1
        elif statement:
            counter += 1
            last = statement
        else:
            prefix = key.split(':')[0]
            if prefix == 'eq':
                equation += 1
                kind, n = 'equation', f'{section}.{equation}'
            elif prefix in ('sec','app'):
                kind, n = 'appendix' if appendix else 'section', section
            elif prefix == 'subsec':
                kind, n = 'subsection', f'{section}.{subsection}'
            elif prefix == 'fig':
                figure += 1
                kind, n = 'figure', str(figure)
            elif prefix == 'tab':
                table += 1
                kind, n = 'table', str(table)
            else:
                kind, n = last, f'{section}.{counter}'
            if key in labels:
                raise ValueError(key)
            labels[key] = dict(kind=kind, number=n)
    for key in paired(source):
        labels['proof-'+key] = dict(kind='proof of '+labels[key]['kind'], number=labels[key]['number'])
    return labels

def bibliography(source, anchors):
    """Run alpha BibTeX privately from the released .bib. Check citation order against the PDF."""
    keys = [k.strip() for group in re.findall(r'\\cite(?:\[[^]]+\])?\{([^}]+)\}',source) for k in group.split(',')]
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root/'refs.bib').write_bytes((ROOT/'refs.bib').read_bytes())
        (root/'reader.aux').write_text('\\relax\n\\citation{'+','.join(dict.fromkeys(keys))+'}\n'
                                      '\\bibstyle{alpha}\n\\bibdata{refs}\n')
        job = subprocess.run([os.environ.get('BIBTEX','bibtex'),'reader'],cwd=root,capture_output=True,text=True)
        if job.returncode:
            raise ValueError(job.stdout[-450:])
        bbl = (root/'reader.bbl').read_text().replace(r'\newblock',' ')
    bbl = bbl[bbl.index(r'\begin{thebibliography}'):].replace(r'{\etalchar{+}}','⁺')
    order = sorted([a for a in anchors if a.startswith('cite.')],
                   key=lambda a:(anchors[a]['page'],-anchors[a]['to'][1]))
    assert [a[5:]for a in order] == re.findall(r'\\bibitem\[[^]]+\]\{([^}]+)\}',bbl)
    return bbl


def article(dest):
    main, source = source_text()
    labels = extract(source)
    title = re.search(r'\\title\{(.*?)\}', main, re.S)[1].replace('\\\\\n', ' ')
    author = re.search(r'\\author\{(.*?)\}', main)[1]
    date = re.search(r'\\date\{(.*?)\}', main)[1]
    abstract = main.split(r'\begin{abstract}')[1].split(r'\end{abstract}')[0]
    with pymupdf.open(PDF) as pdf:
        anchors = pdf.resolve_names()
        for item in labels.values():
            kind = item['kind']
            if kind.startswith('proof'):
                continue
            dest_type = 'theorem' if kind in KINDS else kind
            assert f"{dest_type}.{item['number']}" in anchors, item
    source = source.split(r'\bibliographystyle')[0]+bibliography(source, anchors)
    bib = {key:text for text,key in re.findall(r'^\\bibitem\[([^]]+)\]\{([^}]+)\}',source,re.M)}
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
        tail = ', '+note.replace(r'\S','§').replace('~',' ').replace('--','–') if note else ''
        links = [f'<a href="#bib-{k}">{bib[k]}</a>' for k in map(str.strip,keys.split(','))]
        return mark('['+', '.join(links)+escape(tail)+']', False)

    section_number = None
    subsection = star = 0

    def section(m):
        nonlocal section_number, subsection, star
        kind, name, key = m.groups()
        if kind == 'subsection*':
            star += 1
            return mark(f'<h4 id="subsec-star-{star}">{name}</h4>')
        if kind == 'subsection':
            subsection += 1
            n = f'{section_number}.{subsection}'
            key = key or 'subsec-'+n
            return mark(f'<h4 id="{key}">{n} {name}</h4>')
        if key:
            n = labels[key]['number']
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
    assignments = iter(paired(source))

    def statement(m):
        kind, name, key, body = m.groups()
        if kind == 'proof':
            key = next(assignments)
            assert key and key not in proofs, key
            proofs.add(key)
            head = name or 'Proof'
            opening = f'<div class="written" id="proof-{key}" data-for="{key}"><h4>{head.replace("~"," ")}.</h4>'
            closing = '<span class="qed" aria-label="End of proof">□</span></div>'
        else:
            name = escape(name.replace('--','–'))
            head = f'{kind.title()} {labels[key]["number"]}'
            opening = (f'<div class="statement" id="{key}" data-for="{key}"><h3>'
                       f'<a href="#{key}">{head}</a> {name}</h3>')
            closing = '</div>'
        return mark(opening)+body+mark(closing)

    def float_block(m):
        kind, body = m.groups()
        key = re.search(r'\\label\{([^}]+)\}',body)[1]
        n = labels[key]['number']
        caption = re.search(r'\\caption\{(.*?)\}\s*\\label',body,re.S)[1]
        if kind == 'figure':
            # Crop the original TikZ illustrations, preserving the PDF typography.
            clip, alt = {
                '1': ((76,74,520,216),'Contractions of a diagonal tensor. A single coordinate produces rank one and identifies an axis.'),
                '2': ((76,467,520,651),'Three transition maps along overlapping minimum supports return to the first site and define a holonomy.'),
                '3': ((76,379,520,543),'Schematic defect landscape showing the local radius, cleaning threshold and gap to product Cliffords outside the symmetry group.')
            }[n]
            dest.mkdir(exist_ok=True,parents=True)
            with pymupdf.open(PDF) as pdf:
                page = pdf[anchors['figure.'+n]['page']]
                page.get_pixmap(clip=clip,matrix=pymupdf.Matrix(3,3)).save(dest/f'ame-{n}.png')
            content = mark(f'<img src="@route/ame-{n}.png" alt="{alt}" width="888" loading="lazy">')
        else:
            content = re.search(r'\\begin\{tabular\}.*?\\end\{tabular\}',body,re.S)[0]
            content = re.sub(r'L\{([^}]+)\}',r'p{\1}',content)
        return (mark(f'<figure id="{key}">')+content+
                mark(f'<figcaption>{kind.title()} {n}. ')+caption+mark('</figcaption></figure>'))

    raw = source.split(r'\begin{thebibliography}')[0].replace(r'\appendix','')
    raw = re.sub(r'\\Needspace\{[^}]+\}|\\footnotesize', '', raw)
    raw = raw.replace(r'\text{for every \(A\) and \(i,j\in A\)}',
                      r'\text{for every }A\text{ and }i,j\in A')
    raw = re.sub(r'\\(eqref|ref)\{([^}]+)\}',ref,raw)
    raw = re.sub(r'\\cite(?:\[([^]]+)\])?\{([^}]+)\}',cite,raw)
    raw = re.sub(r'\\begin\{(figure|table)\}\[[^]]+\](.*?)\\end\{\1\}', float_block,raw,flags=re.S)
    raw = re.sub(r'\\(section|subsection\*?)\*?\{([^}]+)\}(?:\s*\\label\{([^}]+)\})?', section, raw)
    raw = re.sub(r'\\begin\{(lemma|proposition|theorem|corollary|remark|proof)\}(?:\[([^]]+)\])?'
                 r'(?:\s*\\label\{([^}]+)\})?%?(.*?)\\end\{\1\}',statement,raw,flags=re.S)
    # The introductory statement points forward to the uniform transport theorem.
    assert proofs | {'thm:quantitative-rounding'} == {k for k,v in labels.items() if v['kind'] in KINDS[:-1]}
    raw = raw.replace(r'\begin{split}',r'\begin{aligned}').replace(r'\end{split}',r'\end{aligned}')
    raw = re.sub(r'\\begin\{equation\}(.*?)\\end\{equation\}',lambda m:equation(m[1]),raw,flags=re.S)
    raw = re.sub(r'\\paragraph\{([^}]+)\}',r'\\textbf{\1} ',raw)
    raw = mark(
        f'<h1 id="paper-start">{escape(title)}</h1><p class="byline">{author} · {date}</p>'
        '<div class="reader-feedback">Experimental reader · '
        '<a href="mailto:tavis@damnsimple.com?subject=Reader%20feedback%20%E2%80%94%20AME-LU">'
        'Email feedback</a></div><h4>Abstract</h4>'
    )+abstract+raw
    raw += mark('<h2 id="references">References</h2><ol class="bibliography" style="list-style:none">')
    for key, entry in re.findall(r'\\bibitem\[[^]]+\]\{([^}]+)\}(.*?)(?=\\bibitem|\\end\{thebibliography\})',source,re.S):
        raw += mark(f'<li id="bib-{key}">[{bib[key]}] ')+entry+mark('</li>')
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
    assert html.count('<img src="@route/ame-') == 3
    assert html.count('class="equation"') == 15
    assert html.count('class="statement"') == 53
    assert html.count('class="written"') == 46
    assert all(html.count(f'id="{key}"')==1 for key in labels)
    disclosure = source.split(r'\section*{AI assistance disclosure}')[1].split(r'\begin{thebibliography}')[0].strip()
    html = re.sub(r'(<h2 id="ai-assistance-disclosure">.*?</h2>\s*)<p>.*?</p>',
                  lambda m: m[1]+'<p>'+escape(disclosure,quote=False)+'</p>', html, flags=re.S)
    assert escape(disclosure,quote=False) in html
    assert html.count('<table') == source.count(r'\begin{tabular}')
    assert html.count('<li id="bib-') == len(bib)
    assert html.count('href="#bib-') == sum(len(keys.split(',')) for keys in
        re.findall(r'\\cite(?:\[[^]]+\])?\{([^}]+)\}',source))
    for key, info in labels.items():
        refs = len(re.findall(r'\\(?:eqref|ref)\{' + re.escape(key) + r'\}',source))
        self_link = info['kind'] in ('equation','lemma','theorem','proposition','corollary','remark')
        assert html.count(f'href="#{key}"') == refs + self_link, key
    files = tuple(name for name in ('ame_symbols.tex','ame_more.tex') if Path(__file__).with_name(name).exists())
    symbols = json.dumps(notation.glossary(labels,files=files),ensure_ascii=False).replace('</',r'<\/')
    html = re.sub(r'<li id="bib-[^"]+">.*?</li>', lambda m: link_local_paper(m,dest.parents[2]), html, flags=re.S)
    return html + f'<script id="notation" type="application/json">{symbols}</script>'
