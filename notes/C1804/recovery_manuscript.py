"""Build the compositional-recovery reading view from released TeX and PDF."""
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

ROOT = Path.home() / 'src/math-papers/compositional-recovery'
PDF = ROOT / 'compositional_recovery.pdf'
KINDS = ('lemma','proposition','corollary','theorem')


def source_text():
    main = (ROOT/'compositional_recovery.tex').read_text()
    source = main.split(r'\end{abstract}')[1]
    for folder in ['sections', 'figures']:
        source = re.sub(r'\\input\{('+folder+r'/[^}]+)\}', lambda m:(ROOT/(m[1]+'.tex')).read_text(),source)
    for name in ('Introduction','Conclusion'):
        heading = r'\section{'+name+'}'
        source = source.replace(heading, heading+r'\label{sec:'+name.lower()+'}')
    return main, source


def extract(source):
    """Number the main body and the appendix using the released counter conventions."""
    labels = {}
    sec = equation = figure = 0
    for m in re.finditer(r'\\(appendix|section\{|subsection\{|begin\{(theorem|lemma|proposition|corollary)\}|label\{([^}]+)\})', source):
        tag, statement, key = m.groups()
        if tag == 'appendix':
            sec = 'appendix'
        elif tag == 'section{':
            sec = 'A' if sec == 'appendix' else sec+1
            counter = subsection = 0
        elif tag == 'subsection{':
            subsection += 1
        elif statement:
            counter += 1
            last = statement
        else:
            prefix = key.split(':')[0]
            if prefix == 'eq':
                equation += 1
                kind, n = 'equation', str(equation)
            elif prefix == 'sec':
                kind, n = ('subsection', f'{sec}.{subsection}') if subsection else (
                    'appendix' if sec=='A' else 'section', str(sec))
            elif prefix == 'fig':
                figure += 1
                kind, n = 'figure', str(figure)
            elif prefix == 'tab':
                kind, n = 'table', '1'
            elif prefix == 'ex':
                kind, n = 'example', 'Running example'
            else:
                kind, n = last, f'{sec}.{counter}'
            if key in labels:
                raise ValueError(key)
            labels[key] = dict(kind=kind, number=n)
    for key in re.findall(r'\\proves\{([^}]+)\}',source):
        labels['proof-'+key] = dict(kind='proof of '+labels[key]['kind'], number=labels[key]['number'])
    return labels


def bibliography(source, anchors):
    """Run plain BibTeX privately from the released .bib. Check citation order against the PDF."""
    keys = [k.strip() for group in re.findall(r'\\cite(?:\[[^]]+\])?\{([^}]+)\}',source) for k in group.split(',')]
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root/'refs.bib').write_bytes((ROOT/'refs.bib').read_bytes())
        (root/'reader.aux').write_text('\\relax\n\\citation{'+','.join(dict.fromkeys(keys))+'}\n'
                                      '\\bibstyle{plain}\n\\bibdata{refs}\n')
        job = subprocess.run([os.environ.get('BIBTEX','bibtex'),'reader'],cwd=root,capture_output=True,text=True)
        if job.returncode:
            raise ValueError(job.stdout[-450:])
        bbl = (root/'reader.bbl').read_text().replace(r'\newblock',' ')
    order = sorted([a for a in anchors if a.startswith('cite.')],
                   key=lambda a:(anchors[a]['page'],-anchors[a]['to'][1]))
    assert [a[5:]for a in order] == re.findall(r'\\bibitem\{([^}]+)\}',bbl)
    return bbl


def article(dest):
    main, source = source_text()
    # KaTeX supports the embedding arrow but not TeX's component glyphs.
    source = source.replace(r'\lhook\joinrel\longrightarrow', r'\hookrightarrow')
    labels = extract(source)
    title = re.search(r'\\title\{(.*?)\}', main, re.S)[1].replace('\\\\\n', ' ')
    author = re.search(r'\\author\{(.*?)\}', main)[1]
    date = re.search(r'\\date\{(.*?)\}', main)[1]
    abstract = main.split(r'\begin{abstract}')[1].split(r'\end{abstract}')[0]
    with pymupdf.open(PDF) as pdf:
        anchors = pdf.resolve_names()
        for item in labels.values():
            kind = item['kind']
            if kind.startswith('proof') or kind == 'example':
                continue
            dest_type = 'theorem' if kind in KINDS else kind
            assert f"{dest_type}.{item['number']}" in anchors, item
    source = source.split(r'\bibliographystyle')[0]+bibliography(source, anchors)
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
        content, caption = body.split(r'\caption{',1)
        caption = caption.split(r'\label{')[0].strip().removesuffix('}')
        if kind == 'figure':
            # Preserve the TikZ node order and labels, reflow the text at reading size.
            boxes = re.findall(r'\\node\[.*?\]\s*\((\w+)\)[^{]*\{(.*?)\};',content,re.S)
            layout, order = {
                '1': ('hierarchy', 'full labels supports compose reliability rghw'),
                '2': ('pipeline', 'input compile solve output')
            }[n]
            assert [name for name, _ in boxes] == order.split()
            def box(name,text):
                text = escape(text).replace('--','–').replace(r'\\','<br>')
                text = re.sub(r'\$(.*?)\$',lambda m:r'\('+m[1]+r'\)',text)
                return f'<div class="flow-{name}">{text}</div>'
            content = mark(f'<div class="recovery-flow {layout}">'+
                           ''.join(box(*item) for item in boxes)+'</div>')
        else:
            content = content.replace(r'\centering','').replace(r'\small','')
        return (mark(f'<figure id="{key}">')+content+
                mark(f'<figcaption>{kind.title()} {n}. ')+caption+mark('</figcaption></figure>'))

    raw = source.split(r'\begin{thebibliography}')[0].replace(r'\appendix','')
    raw = re.sub(r'\\Needspace\{[^}]+\}|\\footnotesize', '', raw)
    raw = re.sub(r'\\(?:uses|imports|coverage|evidence|lean)\{[^}]*\}%?', '', raw)
    raw = re.sub(r'\\(eqref|ref)\{([^}]+)\}',ref,raw)
    raw = re.sub(r'\\cite(?:\[([^]]+)\])?\{([^}]+)\}',cite,raw)
    raw = re.sub(r'\\begin\{(figure|table)\}\[H\](.*?)\\end\{\1\}', float_block,raw,flags=re.S)
    raw = raw.replace(r'\label{ex:running-recovery}', '')
    raw = raw.replace(r'\paragraph{A running example.}',mark('<h4 id="ex:running-recovery">A running example.</h4>'))
    raw = re.sub(r'\\(part|section|subsection)\*?\{([^}]+)\}(?:\s*\\label\{([^}]+)\})?', section, raw)
    raw = re.sub(r'\\begin\{(lemma|proposition|theorem|corollary|proof)\}(?:\[([^]]+)\])?'
                 r'(?:\s*\\label\{([^}]+)\})?%?(.*?)\\end\{\1\}',statement,raw,flags=re.S)
    assert proofs | {'thm:main'} == {k for k,v in labels.items() if v['kind'] in KINDS}
    raw = re.sub(r'\\proves\{[^}]*\}%?', '', raw)
    raw = raw.replace(r'\begin{split}',r'\begin{aligned}').replace(r'\end{split}',r'\end{aligned}')
    raw = re.sub(r'\\begin\{equation\}(.*?)\\end\{equation\}',lambda m:equation(m[1]),raw,flags=re.S)
    def aligned(m):
        return ''.join(equation(row.replace('&&',r'\qquad ').replace('&',''))
                       for row in m[1].split(r'\\'))
    raw = re.sub(r'\\begin\{align\}(.*?)\\end\{align\}',aligned,raw,flags=re.S)
    # KaTeX has no multicolumn. Preserve the two groups as HTML table headers.
    def cost_table(m):
        body = m[1].split(r'\\',1)[1].replace(r'\hline','')
        rows = []
        for row in body.strip().split(r'\\'):
            cells = [r'\('+escape(x.strip())+r'\)' for x in row.split('&')]
            assert len(cells)==5
            rows.append('<tr><td>'+'</td><td>'.join(cells)+'</td></tr>')
        return mark('<div style="overflow:auto"><table><thead><tr><th></th><th colspan="2">initial</th>'
                    r'<th colspan="2">\(y_{a12}\) unavailable</th></tr></thead><tbody>'+
                    ''.join(rows)+'</tbody></table></div>')
    raw = re.sub(r'\\\[\s*\\begin\{array\}\{c\|cc\|cc\}(\s*&\\multicolumn.*?)\\end\{array\}\s*\\\]',
                 cost_table,raw,flags=re.S)
    raw = re.sub(r'\\paragraph\{([^}]+)\}',r'\\textbf{\1} ',raw)
    raw = mark(
        f'<h1 id="paper-start">{escape(title)}</h1><p class="byline">{author} · {date}</p>'
        '<div class="reader-feedback">Experimental reader · '
        '<a href="mailto:tavis@damnsimple.com?subject=Reader%20feedback%20%E2%80%94%20Compositional-Recovery">'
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
    assert html.count('class="recovery-flow ') == 2
    assert html.count('class="equation"') == 45
    assert html.count('class="statement"') == 33
    assert html.count('class="written"') == 32
    assert all(html.count(f'id="{key}"')==1 for key in labels)
    disclosure = source.split(r'\section*{AI assistance disclosure}')[1].split(r'\appendix')[0].strip()
    html = re.sub(r'(<h2 id="ai-assistance-disclosure">.*?</h2>\s*)<p>.*?</p>',
                  lambda m: m[1]+'<p>'+escape(disclosure,quote=False)+'</p>', html, flags=re.S)
    assert escape(disclosure,quote=False) in html
    assert html.count('<table') == source.count(r'\begin{tabular}') + 1
    assert html.count('<li id="bib-') == len(bib)
    assert html.count('href="#bib-') == sum(len(keys.split(',')) for keys in
        re.findall(r'\\cite(?:\[[^]]+\])?\{([^}]+)\}',source))
    for key, info in labels.items():
        refs = len(re.findall(r'\\(?:eqref|ref)\{' + re.escape(key) + r'\}',source))
        self_link = info['kind'] in ('equation','lemma','theorem','proposition','corollary')
        assert html.count(f'href="#{key}"') == refs + self_link, key
    symbols = json.dumps(notation.glossary(labels,files=('recovery_symbols.tex',)),ensure_ascii=False).replace('</',r'<\/')
    html = re.sub(r'<li id="bib-[^"]+">.*?</li>', lambda m: link_local_paper(m,dest.parents[2]), html, flags=re.S)
    return html + f'<script id="notation" type="application/json">{symbols}</script>'
